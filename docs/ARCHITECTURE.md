# Architecture / Architektur
Decision: an adapter-based product, not a fork of Chromium in Wave 01.
- Desktop: Python/PySide6 Qt WebEngine; source shared by Windows, Linux and macOS. Target CPU architectures depend on available upstream wheels.
- Android: Java / Android System WebView, updated by system provider; a prototype rather than a standalone browser engine. No WebView JavaScript bridge.
- iOS/iPadOS: investigate WKWebView first; separate BrowserEngineKit/entitlement research for Chromium. No iOS implementation in this wave.
- Future: evaluate native Chromium fork vs embedded engine after measuring security-update latency, extension support, build resources, distribution and licenses.
- Shared design: Nexus palette #0b1020 / #42d9ff / #ba68ff, accessible native controls, keyboard navigation; motion off by default. Share policy fixtures across engines in later waves.
- Privacy: desktop ephemeral profile; Android storage is not equivalent to incognito. Do not claim anonymity or a verified sandbox.
Sources: https://doc.qt.io/qtforpython-6/overviews/qtwebengine-overview.html ; https://developer.android.com/develop/ui/views/layout/webapps/jetpack-webkit-overview ; https://developer.apple.com/support/alternative-browser-engines/
