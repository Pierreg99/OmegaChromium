# Wave 02 — platform capability and dependency inventory / Plattformdiagnose

## Evidence
Main baseline eaac7b5c1a0976a00be748a78b7b6e1bd3aa5cd2 has the same tree as Wave 01 PR #1 head. Actions run [49742731321](https://github.com/Pierreg99/OmegaChromium/actions/runs/49742731321) completed successfully on Windows, Ubuntu and macOS, with compileall and unittest steps successful. This is historical core evidence, not a native browser build.

Run `python -m omega.platforms` for JSON platform/architecture and PySide6 distribution metadata. It never imports Qt or certifies that a native engine starts. Seven new unit tests executed locally, passing; compileall on the two new Python sources succeeded. Local Linux x86_64 inventory reported no installed PySide6 packages. Native acceptance remains NOT_RUN. Historical navigation tests are preserved for CI.

## Dependency inventory and release gates
Desktop: PySide6, PySide6-Essentials, PySide6-Addons and shiboken6 are not locked; inspect exact Qt/Chromium version, wheel availability, license and advisories before choosing a supported version. Android: AGP 8.7.3, SDK 35, JDK 17, Gradle 8.9 documented; system WebView version depends on provider and device. No dependency upgrade, advisory clearance, SBOM, native build or signed artifact is claimed. iOS/iPadOS remain planned. No new packages installed.

DE: Plattformdiagnose trennt Soll-Plattform, installierte Pakete und native Abnahme. Eine installierte Bibliothek ist kein Nachweis eines funktionierenden Browsers. Lockfile, Lizenzprüfung, SBOM, CVE-Prüfung und native Smoke-Tests bleiben offen.

Next: reviewed platform-specific dependency lock, native Qt smoke test and Android build with actual tools and authorized resource budget. Then expand Nexus UI. No automatic merge or production release.

## Remote CI update — 2026-12-16
[Run 49812415932](https://github.com/Pierreg99/OmegaChromium/actions/runs/49812415932) at `e12a359310e196adc51644fc372d1f44c902f7a0`: all three OS jobs passed compileall and unittest; Ubuntu job log explicitly confirms 15 tests OK. No native build was performed by this workflow. See [handover](HANDOVER.md) for next gates.
