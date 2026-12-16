# Ω OmegaChromium · HYPERFUTURE ULTRA

![Omega Nexus](docs/assets/omega-banner.svg)

[Architecture / Architektur](docs/ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md) · [Security](docs/SECURITY.md) · [Masterclass DE/EN](docs/MASTERCLASS.md) · [Wave 02 evidence](docs/WAVE-02.md) · [Engineering handover](docs/HANDOVER.md)

## EN — Multiplatform browser laboratory
Chromium-powered desktop prototype (Qt WebEngine), native Android System WebView prototype, and an explicitly separate iOS/iPadOS research track. Not a Chromium fork or production browser yet.

| Platform | Source status | Native evidence |
|---|---|---|
| Windows / Linux / macOS | Shared desktop source | GUI not run |
| Android | Native Java WebView source | APK not built |
| iOS / iPadOS | Architecture only | Not implemented |

### Desktop development
Python 3.11+ and a supported, security-reviewed PySide6 distribution with Qt WebEngine:
```sh
python -m pip install PySide6
python -m omega.platforms
python -m omega.desktop
python -m unittest discover -s tests -v
```
For development only; resolve and lock the dependency before release. Do not disable Chromium sandboxing.

### Android development
Open `android/` in Android Studio; use JDK 17, SDK 35 and Gradle 8.9 with AGP 8.7.3. Run `gradle :app:assembleDebug` in that directory. A Gradle wrapper, signing, SDK upgrades and device validation remain open.

## DE — Browser der nächsten Generation
Eigene futuristische Oberfläche, native Plattformadapter und kontrollierte Sicherheitsgrenzen. Erste Desktop- und Android-Quellen; keine behauptete Release- oder Geräteabnahme.

**Status:** experimentell. Kein Download einer fertigen Anwendung, keine Cloud-Kosten, kein automatisches Zusammenführen.
