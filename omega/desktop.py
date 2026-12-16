"""Experimental Qt WebEngine desktop shell; no privileged web-to-native bridge."""
import sys
from PySide6.QtCore import QUrl
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QTabWidget, QLabel
from PySide6.QtWebEngineCore import QWebEnginePage, QWebEngineProfile, QWebEngineSettings
from PySide6.QtWebEngineWidgets import QWebEngineView
from .navigation import address_target, navigation_allowed

STYLE = """
QWidget { background: #0b1020; color: #e4efff; font-size: 14px; }
QPushButton, QLineEdit { background: #19253d; border: 1px solid #435c82; border-radius: 9px; padding: 8px; }
QPushButton:hover { border-color: #42d9ff; }
QLineEdit:focus { border: 2px solid #42d9ff; }
QTabBar::tab { background: #151f36; padding: 12px; }
QTabBar::tab:selected { background: #25365a; color: #a5f4ff; }
"""

class Page(QWebEnginePage):
    def acceptNavigationRequest(self, url, kind, is_main_frame):
        if is_main_frame:
            return url.toString() == "about:blank" or navigation_allowed(url.toString())
        return super().acceptNavigationRequest(url, kind, is_main_frame)

    def createWindow(self, kind):
        return None

class Browser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ω OmegaChromium | Nexus")
        self.resize(1200, 800)
        self.profile = QWebEngineProfile(self)  # off-the-record, no persistent profile
        self.profile.downloadRequested.connect(lambda download: download.cancel())
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.address = QLineEdit()
        self.address.setPlaceholderText("Enter HTTPS address")
        self.address.returnPressed.connect(self.navigate)
        self.status = QLabel("NEXUS / HTTPS-only experimental session")
        self.status.setWordWrap(True)
        root = QWidget()
        layout = QVBoxLayout(root)
        bar = QHBoxLayout()
        for title, action in [("Ω New", self.add_tab), ("Back", lambda: self.active().back()),
                              ("Forward", lambda: self.active().forward()),
                              ("Reload", lambda: self.active().reload())]:
            button = QPushButton(title)
            button.clicked.connect(action)
            bar.addWidget(button)
        bar.addWidget(self.address, 1)
        go = QPushButton("Go")
        go.clicked.connect(self.navigate)
        bar.addWidget(go)
        layout.addLayout(bar)
        layout.addWidget(self.tabs, 1)
        layout.addWidget(self.status)
        self.setCentralWidget(root)
        self.tabs.currentChanged.connect(self.sync_address)
        self.shortcuts = [QShortcut(QKeySequence("Ctrl+L"), self, activated=self.address.setFocus),
                          QShortcut(QKeySequence("Ctrl+T"), self, activated=self.add_tab)]
        self.add_tab()

    def active(self):
        return self.tabs.currentWidget()

    def add_tab(self):
        view = QWebEngineView(self.tabs)
        page = Page(self.profile, view)
        settings = page.settings()
        for flag in (QWebEngineSettings.WebAttribute.LocalContentCanAccessFileUrls,
                     QWebEngineSettings.WebAttribute.LocalContentCanAccessRemoteUrls,
                     QWebEngineSettings.WebAttribute.JavascriptCanOpenWindows,
                     QWebEngineSettings.WebAttribute.PluginsEnabled):
            settings.setAttribute(flag, False)
        page.permissionRequested.connect(lambda permission: permission.deny())
        view.setPage(page)
        self.tabs.addTab(view, "Nexus")
        self.tabs.setCurrentWidget(view)
        view.urlChanged.connect(lambda _: self.sync_address())
        view.titleChanged.connect(lambda title: self.update_title(view, title))
        view.setUrl(QUrl("about:blank"))
        self.address.setFocus()

    def update_title(self, view, title):
        index = self.tabs.indexOf(view)
        if index >= 0:
            self.tabs.setTabText(index, title[:36] or "Nexus")

    def sync_address(self, *_):
        if self.active() is not None:
            self.address.setText(self.active().url().toString())

    def close_tab(self, index):
        view = self.tabs.widget(index)
        self.tabs.removeTab(index)
        view.deleteLater()
        if not self.tabs.count():
            self.add_tab()

    def navigate(self):
        try:
            target = address_target(self.address.text())
        except ValueError as exc:
            self.status.setText(str(exc))
            return
        self.status.setText("NEXUS / HTTPS navigation")
        self.active().setUrl(QUrl(target))

def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE)
    window = Browser()
    window.show()
    return app.exec()

if __name__ == "__main__":
    sys.exit(main())
