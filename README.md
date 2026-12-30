# Smart Garage + Astra — дипломный проект

> Контроль климата, газа, света, трекинг радаром, СКУД по лицу и отпечатку, голосовой ассистент **Astra**. Полностью офлайн, 2x Pi, Coral M.2 TPU.

**Отдельная научная работа по локальной детекции лиц:** [введение](./docs/17_TENSOR_ACCELERATION_INTRODUCTION.md), [раздел 1](./docs/18_TENSOR_ACCELERATION_CHAPTER_1.md), [раздел 2](./docs/19_TENSOR_ACCELERATION_CHAPTER_2.md), [раздел 3](./docs/23_TENSOR_ACCELERATION_CHAPTER_3.md), [отдельное заключение](./docs/26_TENSOR_ACCELERATION_CONCLUSION.md) и [список источников](./docs/27_TENSOR_ACCELERATION_REFERENCES.md). [Содержание](./docs/15_TENSOR_ACCELERATOR_CONTEST_OUTLINE.md), [протокол и измерительный инструмент](./research/tensor_acceleration/README.md) ведутся отдельно; [архивный черновик](./docs/16_TENSOR_ACCELERATION_MANUSCRIPT.md) не отражает текущую структуру. Для детектора 320 × 320 в [сводных данных парной серии](./docs/25_TENSOR_ACCELERATION_AUTHOR_FRAME_SUMMARY.md) медианы времени «декодированный кадр → рамки» равны **132,0 / 62,6 мс** (CPU / CPU + Coral M.2), p95 — **141,5 / 63,9 мс**; отношение медиан составляет **≈2,11**. Для 60 пар кадров в сводке указаны 95%-й ДИ **2,08–2,33** и критерий Уилкоксона **$p<0{,}001$**; без первичных журналов и описания метода ДИ эти показатели не пересчитывались. Качество детекции по разметке не оценено, а виртуальное моделирование не представлено как аппаратный опыт.

**Финальная структура для диплома:**
- **Pi4 — SERVER + ASTRA BRAIN** (192.168.4.1): Mosquitto, HA, InfluxDB (история), регулятор (автоматика), Astra Core (Piper TTS + Ollama), ESP control, GarageNet AP
- **Pi5 — PERCEPTION NODE + CORAL** (10.0.0.2): FaceID (BlazeFace Coral + InsightFace), Voice STT (Whisper), Radar LD2450, R503, камера (обычная/USB), Frigate

## 📚 Документация

1.  [**00_ANALYSIS.md**](./docs/00_ANALYSIS.md) — анализ задачи, риски, оценка
2.  [**01_ARCHITECTURE.md**](./docs/01_ARCHITECTURE.md) — базовая архитектура (1 Pi)
3.  [**01b_ARCHITECTURE_OFFLINE_DUAL_PI.md**](./docs/01b_ARCHITECTURE_OFFLINE_DUAL_PI.md) — v2: Офлайн на 2x Pi
4.  [**01c_CORAL_INTEGRATION.md**](./docs/01c_CORAL_INTEGRATION.md) — старый план интеграции Coral: оценки скоростей, **не** результаты измерений
5.  [**07_FINAL_ARCHITECTURE_ASTRA.md**](./docs/07_FINAL_ARCHITECTURE_ASTRA.md) — **v3 ФИНАЛЬНАЯ для диплома: Pi4 Server+Astra, Pi5 Perception+Coral**
6.  [**02_HARDWARE_BOM.md**](./docs/02_HARDWARE_BOM.md) — BOM с ценами DE
7.  [**03_SOFTWARE_PLAN.md**](./docs/03_SOFTWARE_PLAN.md) — софт план, ESPHome, Python
8.  [**04_IMPLEMENTATION_ROADMAP.md**](./docs/04_IMPLEMENTATION_ROADMAP.md) — план на 8 недель
9.  [**05_OFFLINE_SETUP.md**](./docs/05_OFFLINE_SETUP.md) — офлайн настройка, hostapd, RTC, модели
10. [**08_DIPLOMA_TODO.md**](./docs/08_DIPLOMA_TODO.md) — что осталось для диплома, сценарий защиты
11. [`services/regulator/regulator.py`](./services/regulator/regulator.py) — **регулятор: автоматика климата/газа/света (гистерезис, ручной приоритет)**
12. [`services/influx_logger/influx_logger.py`](./services/influx_logger/influx_logger.py) — история MQTT → InfluxDB
13. [`services/astra/astra_core.py`](./services/astra/astra_core.py) — ядро Astra, интент-парсер, MQTT, TTS
14. [`services/face/coral_face_detector.py`](./services/face/coral_face_detector.py) — FaceID на Coral + InsightFace
15. [`services/simulators/garage_simulator.py`](./services/simulators/garage_simulator.py) — **симулятор узлов для макета** (те же MQTT-топики, сценарии gas_leak/person/night)
16. [**12_DEMO_STAND.md**](./docs/12_DEMO_STAND.md) — **макет для диплома: что реальное/что имитируем, демо-сценарий на 5 мин**
17. [**13_PI4_INSTALL.md**](./docs/13_PI4_INSTALL.md) — **установка Pi4 по полочкам: ОС→сеть→Docker→стек→Astra, RAM-таблица**
18. [`frigate/config.yml`](./frigate/config.yml) — Frigate для Pi5 + Coral pci:0
19. [**14_TENSOR_ACCELERATOR_RPI5_STUDY.md**](./docs/14_TENSOR_ACCELERATOR_RPI5_STUDY.md) — принципы тензорных вычислений, математическая модель, сравнение CPU и ускорителя на Pi 5
20. [**15_TENSOR_ACCELERATOR_CONTEST_OUTLINE.md**](./docs/15_TENSOR_ACCELERATOR_CONTEST_OUTLINE.md) — трёхглавное содержание конкурсной работы на согласование
21. [**16_TENSOR_ACCELERATION_MANUSCRIPT.md**](./docs/16_TENSOR_ACCELERATION_MANUSCRIPT.md) — прежний черновик рукописи с отвергнутой структурой; содержимое ещё не перенесено под новое содержание
22. [**17_TENSOR_ACCELERATION_INTRODUCTION.md**](./docs/17_TENSOR_ACCELERATION_INTRODUCTION.md) — введение: задача, методы, полученные результаты и границы исследования
23. [**18_TENSOR_ACCELERATION_CHAPTER_1.md**](./docs/18_TENSOR_ACCELERATION_CHAPTER_1.md) — новый раздел 1 (ориентир ~15 страниц): математические основы, вычисления над тензорами, память, INT8, модели задержки, обзор исследований и выводы
24. [**19_TENSOR_ACCELERATION_CHAPTER_2.md**](./docs/19_TENSOR_ACCELERATION_CHAPTER_2.md) — раздел 2: алгоритм, диагностическая программа, стенд, анализ измерений и выводы (2.1–2.5)
25. [**23_TENSOR_ACCELERATION_CHAPTER_3.md**](./docs/23_TENSOR_ACCELERATION_CHAPTER_3.md) — раздел 3: сопоставление стоимости Pi 5 и Pi 5 + Coral M.2, технические критерии выбора
26. [**Диагностические интервалы двух моделей**](./docs/24_TENSOR_ACCELERATION_AUTHOR_PCIE_MODEL_RANGES.md) — BlazeFace 128 × 128 и SSD-MobileNetV2 300 × 300
27. [**Сводные показатели полного пути**](./docs/25_TENSOR_ACCELERATION_AUTHOR_FRAME_SUMMARY.md) — времена стадий и статистика парной серии
28. [**26_TENSOR_ACCELERATION_CONCLUSION.md**](./docs/26_TENSOR_ACCELERATION_CONCLUSION.md) — отдельное заключение по результатам и границам их применения
29. [**27_TENSOR_ACCELERATION_REFERENCES.md**](./docs/27_TENSOR_ACCELERATION_REFERENCES.md) — список научной литературы с проверенными выходными данными
30. [**research/tensor_acceleration/**](./research/tensor_acceleration/README.md) — воспроизводимый протокол, диагностическая программа измерения времени и тесты

## 🚀 Быстрый старт

```bash
# Pi4 Server + Astra
docker compose -f docker-compose.pi4.yml up -d

# Pi5 Perception + Coral
# Предварительно: установка драйвера Coral по https://github.com/Gr1n95/Raspberry-Pi5-Edge-M.2-Coral_TPU
docker compose -f docker-compose.pi5.yml up -d
```

## 🧠 Astra — голосовой ассистент

- Wake word: "Астра" (openWakeWord)
- STT: faster-whisper small ru на Pi5 -> MQTT astra/stt/text -> Pi4
- Brain: Astra Core на Pi4 — intents + Ollama phi3:mini
- TTS: Piper ru_RU-irina-medium на Pi4

Команды: "Астра, включи свет", "Астра, что с газом", "Астра, кто был в гараже"

## 🔗 Связанные репозитории

- Coral M.2 TPU setup: https://github.com/Gr1n95/Raspberry-Pi5-Edge-M.2-Coral_TPU — используется в этом проекте как ускоритель

## 🚀 Быстрый старт MVP

```bash
# На Raspberry Pi 5
git clone <repo>
cd smart_home
docker-compose up -d mosquitto influxdb
# Прошить ESP32 через ESPHome, подключить BME280
# Проверка данных: mosquitto_sub -t 'garage/#' -v или запрос к InfluxDB http://pi-ip:8086
# Открыть http://pi-ip:8000/docs — API
```

## 🧠 Идея

```
Датчики (ESP32) --MQTT--> Raspberry Pi 5 --реле--> Обогреватель/Вентилятор/Свет
Радар LD2450 --> трекинг людей
Камера + R503 + NFC + PIN --> МФА СКУД --> Замок
USB-микрофон --> Whisper + Piper --> Локальная Алиса
```

## 🔒 Безопасность

- VPN WireGuard, без проброса портов
- Liveness detection для лица
- Механический ключ всегда!
- CO тревога: вытяжка + ворота + Telegram

## Следующие шаги

Смотри ROADMAP. Начни с недели 1 — ядро.

---
Автор: план сгенерирован для проекта умного гаража, Nuremberg 2026
