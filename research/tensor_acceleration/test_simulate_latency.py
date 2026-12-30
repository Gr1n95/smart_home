"""Hardware-free checks for the explicitly hypothetical latency sweep."""

import math
import unittest

from simulate_latency import Ratios, render_sweep


class AnalyticalSimulationTests(unittest.TestCase):
    def test_normalization_matches_illustrative_scenarios(self):
        # The numbers are ASSUMPTIONS in docs/21, not Pi 5 observations.
        baseline = Ratios(12 / 60, 30 / 60, 0)
        extra = Ratios(12 / 60, 30 / 60, 8 / 60)
        slowdown = Ratios(12 / 60, 30 / 60, 55 / 60)
        self.assertAlmostEqual(baseline.frame_speedup, 90 / 42)
        self.assertAlmostEqual(extra.frame_speedup, 90 / 50)
        self.assertAlmostEqual(slowdown.frame_speedup, 90 / 97)

    def test_cpu_rest_attenuates_acceleration_without_extra_cost(self):
        k = 0.2
        speeds = [Ratios(k, r, 0).frame_speedup for r in (0, 0.25, 0.5, 1, 2)]
        self.assertEqual(speeds[0], 1 / k)
        self.assertTrue(all(1 < later < earlier for earlier, later in zip(speeds, speeds[1:])))

    def test_break_even_and_twofold_target(self):
        case = Ratios(k=0.2, r=0.5)
        self.assertAlmostEqual(case.break_even_delta, 0.8)
        self.assertAlmostEqual(case.max_delta_for_target(2), 0.05)
        self.assertAlmostEqual(Ratios(0.2, 0.5, 0.05).frame_speedup, 2)
        self.assertAlmostEqual(Ratios(0.2, 0.5, 0.8).frame_speedup, 1)
        self.assertLess(Ratios(0.2, 0.5, 1).frame_speedup, 1)
        self.assertAlmostEqual(Ratios(0.2, 0.6).frame_speedup, 2)
        self.assertLess(Ratios(0.2, 1).frame_speedup, 2)

    def test_rejects_invalid_hypotheses_and_targets(self):
        for values in ((0, 0, 0), (-1, 0, 0), (1, -1, 0), (1, 0, -0.1),
                       (math.inf, 0, 0), (1, math.nan, 0),
                       (1, 1e308, 1e308)):
            with self.subTest(values=values), self.assertRaises(ValueError):
                Ratios(*values)
        with self.assertRaises(ValueError):
            Ratios(0.2, 0.5).max_delta_for_target(0)
        with self.assertRaises(ValueError):
            render_sweep([], [0], [0])
        with self.assertRaises(ValueError):
            render_sweep([0.2], [0], [-1])

    def test_output_discloses_origin_and_is_deterministic(self):
        first = render_sweep([0.2], [0.5], [0, 0.8, 1])
        self.assertEqual(first, render_sweep([0.2], [0.5], [0, 0.8, 1]))
        self.assertIn("НЕ ИЗМЕРЕНИЕ", first)
        self.assertIn("ANALYTICAL_SIMULATION_ONLY", first)
        self.assertIn("| 0.5 | 2.143 |", first)
        self.assertIn("| 0.5 | 1.000 |", first)
        self.assertIn("| 0.5 | 0.882 |", first)
        self.assertNotIn("runs.csv", first)  # Do not imitate actual run logs.


if __name__ == "__main__":
    unittest.main()
