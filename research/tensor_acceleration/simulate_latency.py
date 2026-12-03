#!/usr/bin/env python3
"""Dimensionless analytical sensitivity sweep — NOT a Pi 5 / Coral benchmark.

No model, frames, interpreter, timer or accelerator are used. Inputs are
hypothetical ratios; outputs are consequences of the stated latency equation.
The report is explicitly labeled to prevent confusion with hardware results.
"""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class Ratios:
    """Hypothetical costs normalized by the CPU model-invocation time.

    k = I_accelerated / I_cpu; r = R_cpu / I_cpu;
    delta = (R_accelerated - R_cpu) / I_cpu.
    R is the rest of frame-to-boxes latency after subtracting invoke().
    """

    k: float
    r: float
    delta: float = 0.0

    def __post_init__(self) -> None:
        if any(not math.isfinite(x) for x in (self.k, self.r, self.delta)):
            raise ValueError("All input ratios must be finite")
        if self.k <= 0 or self.r < 0 or self.r + self.delta < 0:
            raise ValueError("Require k > 0, r >= 0 and r + delta >= 0")
        if not math.isfinite(1 + self.r) or not math.isfinite(self.k + self.r + self.delta):
            raise ValueError("Normalized total latency must be finite")

    @property
    def cpu_total(self) -> float:
        return 1 + self.r

    @property
    def accelerated_total(self) -> float:
        return self.k + self.r + self.delta

    @property
    def frame_speedup(self) -> float:
        return self.cpu_total / self.accelerated_total

    @property
    def break_even_delta(self) -> float:
        """Acceleration helps (S > 1) iff delta < this value."""
        return 1 - self.k

    def max_delta_for_target(self, target: float) -> float:
        """S >= target iff delta <= this value (for valid input ratios)."""
        if not math.isfinite(target) or target <= 0:
            raise ValueError("Target speedup must be positive and finite")
        return self.cpu_total / target - self.k - self.r


def render_sweep(k_values: Sequence[float], r_values: Sequence[float],
                 deltas: Sequence[float]) -> str:
    """Create a reproducible *analytical* Markdown report, not measurement logs."""
    if not k_values or not r_values or not deltas:
        raise ValueError("Supply at least one k, r and delta")
    lines = [
        "# ВЫЧИСЛИТЕЛЬНОЕ МОДЕЛИРОВАНИЕ — НЕ ИЗМЕРЕНИЕ PI 5 / CORAL",
        "",
        "Происхождение: ANALYTICAL_SIMULATION_ONLY; все k, r, δ — заданные отношения,",
        "а не измеренные задержки. Таблицы содержат только рассчитанное S_кадр.",
        "I_ЦП нормировано к 1; S_кадр=(1+r)/(k+r+δ).",
        "k=I_уск/I_ЦП; r=R_ЦП/I_ЦП; δ=(R_уск−R_ЦП)/I_ЦП.",
        "Захват и декодирование не входят в T_кадр.",
        "",
    ]
    for delta in deltas:
        lines += [
            f"## Условный параметр δ = {delta:g}",
            "",
            "| r / k (оба заданы) | " + " | ".join(f"{k:g}" for k in k_values) + " |",
            "|---:" + "|---:" * len(k_values) + "|",
        ]
        for r in r_values:
            values = [Ratios(k, r, delta).frame_speedup for k in k_values]
            lines.append("| " + f"{r:g}" + " | " + " | ".join(f"{s:.3f}" for s in values) + " |")
        lines.append("")
    lines += [
        "Условие выигрыша: S_кадр>1 тогда и только тогда, когда δ<1−k.",
        "Ни одна ячейка не подтверждает скорость или качество реального устройства.",
    ]
    return "\n".join(lines) + "\n"


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--k", nargs="+", type=float, default=[0.2, 0.5, 0.8, 1.25],
                        help="ASSUMED accelerated/CPU invoke ratios")
    parser.add_argument("--r", nargs="+", type=float, default=[0, 0.25, 0.5, 1, 2],
                        help="ASSUMED CPU rest-of-frame / CPU invoke ratios")
    parser.add_argument("--delta", nargs="+", type=float, default=[0, 0.2, 0.8, 1],
                        help="ASSUMED change in rest-of-frame / CPU invoke")
    args = parser.parse_args(argv)
    try:
        report = render_sweep(args.k, args.r, args.delta)
    except ValueError as exc:
        parser.error(str(exc))
    print(report, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
