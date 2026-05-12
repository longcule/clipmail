import sys
import logging
import traceback
from pathlib import Path

# Log to file so we can see errors from the built .app
_log_dir = Path.home() / "Library" / "Logs" / "ClipMail"
_log_dir.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    filename=str(_log_dir / "clipmail.log"),
    level=logging.DEBUG,
    format="%(asctime)s %(levelname)s %(message)s",
)

def _excepthook(exc_type, exc_value, exc_tb):
    logging.error("Uncaught exception", exc_info=(exc_type, exc_value, exc_tb))
    sys.__excepthook__(exc_type, exc_value, exc_tb)

sys.excepthook = _excepthook

from PyQt6.QtWidgets import QApplication, QSystemTrayIcon, QMenu
from PyQt6.QtGui import QIcon, QPixmap, QColor, QPainter
from PyQt6.QtCore import Qt

import config
from clipboard_monitor import ClipboardMonitor
from toolbar import FloatingToolbar
from popup import EmailPopup
from settings_dialog import SettingsDialog


def make_tray_icon() -> QIcon:
    px = QPixmap(22, 22)
    px.fill(Qt.GlobalColor.transparent)
    p = QPainter(px)
    p.setBrush(QColor("#7070ff"))
    p.setPen(Qt.PenStyle.NoPen)
    p.drawRoundedRect(2, 2, 18, 18, 4, 4)
    p.end()
    return QIcon(px)


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    # Show settings dialog on first launch or if config is missing
    if not config.is_configured():
        dlg = SettingsDialog()
        if dlg.exec() != SettingsDialog.DialogCode.Accepted:
            sys.exit(0)

    # System tray
    tray = QSystemTrayIcon(make_tray_icon(), app)
    menu = QMenu()
    menu.addAction("ClipMail running…").setEnabled(False)
    menu.addSeparator()

    def open_settings():
        dlg = SettingsDialog()
        dlg.exec()

    menu.addAction("Settings…", open_settings)
    menu.addSeparator()
    menu.addAction("Quit", app.quit)
    tray.setContextMenu(menu)
    tray.setToolTip("ClipMail — copy text to draft an email")
    tray.show()

    # Floating toolbar
    toolbar = FloatingToolbar()

    _popup = None

    def on_email_requested(text: str):
        nonlocal _popup
        _popup = EmailPopup(text)
        _popup.show()

    toolbar.email_requested.connect(on_email_requested)

    # Clipboard monitor
    monitor = ClipboardMonitor()
    monitor.text_copied.connect(toolbar.show_near_cursor)
    monitor.start()

    ret = app.exec()
    monitor.stop()
    sys.exit(ret)


if __name__ == "__main__":
    main()
