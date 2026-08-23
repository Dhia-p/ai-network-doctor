# AI Network Doctor

> **A production-ready, modern, Python-built Android network diagnostic tool with on-device AI explanations.**
> Designed & developed by **Eng. Dhia Sadek Abbas** — *Telecommunications & Networks Engineer.*

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)]()
[![Python](https://img.shields.io/badge/python-3.11-blue)]() [![KivyMD](https://img.shields.io/badge/KivyMD-1.1.1-blue)]() [![Material 3](https://img.shields.io/badge/Material%20Design-3-success)]()

![AI Network Doctor Hero](assets/icon.png)

## ✨ Features

- **One-Tap Scan** — a single floating button triggers a full real-time network audit.
- **Live Telemetry** — animated radial gauges for **Latency**, **Download Speed**, **WiFi RSSI**, and **Packet Loss**.
- **AI Insights** — a rule-based expert engine (built from real-world telecom knowledge) translates raw metrics into plain-English diagnoses and prioritized recommendations.
- **Auto-detected Cellular** — reads **RSSI / RSRP / RSRQ / SINR** straight from Android's `WifiManager` and `TelephonyManager` via **Pyjnius**.
- **History** — every scan is persisted to local JSON; browse past runs from the *Network Logs* tab.
- **Modern UI** — Material Design 3, dark-first, glassmorphism cards, electric-blue / cyan accent system.
- **Built & signed for Google Play** — bundled as an `.aab` via `buildozer`.

## 📐 Project Layout

```
ai_network_doctor/
├── main.py                # Entry point
├── app.py                 # MDApp class & screen shell
├── requirements.txt
├── buildozer.spec         # Android build recipe
├── PERMISSIONS.md         # Android permission explanations
├── PLAY_STORE_CHECKLIST.md
│
├── ui/
│   ├── theme.py           # All color tokens
│   └── style.kv           # Reusable classes (BaseCard, GlowButton …)
│
├── core/
│   ├── diagnostics.py     # Real network probes (subprocess + pyjnius)
│   ├── ai_analyzer.py     # Expert-rules AI diagnosis
│   ├── scan_controller.py # Threaded orchestrator
│   └── log_manager.py     # Persistent scan history
│
├── screens/
│   ├── shell.py           # Bottom-navigation shell
│   ├── home.py            # Dashboard + Start Scan
│   ├── insights.py        # AI Insights tab
│   ├── logs.py            # Network Logs tab
│   └── about.py           # Developer credits
│
├── widgets/
│   ├── gauge.py           # Animated radial gauge
│   ├── glass_card.py      # Glassmorphism MDCard
│   └── status_pill.py     # Compact verdict widget
│
├── data/
│   └── troubleshooting.py # Knowledge base
│
└── assets/                # icon.png, presplash.png, fonts
```

## 🚀 Quick start — desktop preview

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

You'll get the full UI with simulated metrics (no Android). The screen will fit to your desktop window.

## 🤖 Build for Android (`debug.apk`)

```bash
pip install buildozer cython==0.29.36
buildozer -v android debug
# Output → bin/ai_network_doctor-1.0.0-debug.apk
```

Install on a device:

```bash
adb install bin/ai_network_doctor-1.0.0-debug.apk
```

## 🌐 Build for Google Play (`.aab`)

```bash
# 0. Generate a release keystore (one-time):
keytool -genkeypair -v -keystore release.jks -alias ainw \
        -keyalg RSA -keysize 2048 -validity 10000

# 1. Configure buildozer.spec → p4a section has the signing block commented out.
# 2. Build the AAB:
buildozer android release
buildozer android aab
# 3. Output: bin/ai_network_doctor-1.0.0.aab
```

For full Play Store launch instructions see **[PLAY_STORE_CHECKLIST.md](PLAY_STORE_CHECKLIST.md)**.

## 🔐 Permissions

All required Android permissions and their rationale are documented in **[PERMISSIONS.md](PERMISSIONS.md)**. The short list is:

| Permission                  | Why                                              |
| ---------------------------- | ------------------------------------------------ |
| `INTERNET`                   | Run network probes and AI logic                  |
| `ACCESS_NETWORK_STATE`       | Detect active interface (Wi-Fi / cellular)       |
| `ACCESS_WIFI_STATE`          | Read SSID / RSSI                                 |
| `CHANGE_WIFI_STATE`          | Trigger Wi-Fi re-association                    |
| `ACCESS_FINE_LOCATION`       | Android 8+ requires this to expose SSID          |
| `ACCESS_COARSE_LOCATION`     | Backup location density                          |
| `READ_PHONE_STATE`           | Read network operator / type                     |
| `ACCESS_CELL_LOCATION`       | Cellular RSRP / RSRQ                             |
| `WAKE_LOCK`                  | Keep screen on during scan                       |
| `FOREGROUND_SERVICE`         | Long-running diagnostics                         |
| `POST_NOTIFICATIONS`         | Notification of scan completion (Android 13+)    |

## 🧠 The "AI" Engine

`AIAnalyzer` consolidates six thresholds across latency, jitter, packet loss, download, RSSI, and RSRP into a 0–100 health score and an `Excellent / Good / Moderate / Poor` verdict. The knowledge base (`data/troubleshooting.py`) matches detected conditions to:

- **Plain-English explanations** of *why* the user is seeing the issue.
- **Prioritized recommendations** with icons and one-line action items.

This is intentionally **on-device** — no network requests for AI, no telemetry, no tracking.

## 👨‍💻 Credits

| Role              | Name |
| ----------------- | ---- |
| Design / Dev      | **Eng. Dhia Sadek Abbas**           |
| Title             | Telecommunications & Networks Engineer |
| License           | MIT                                  |

---

> _"A network is only as good as the engineer's ability to read it."_
> — Eng. Dhia Sadek Abbas
