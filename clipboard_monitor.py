from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QObject, QTimer, pyqtSignal


class ClipboardMonitor(QObject):
    """Polls clipboard from the main thread via QTimer — works across all apps on macOS."""
    text_copied = pyqtSignal(str)

    MIN_LENGTH = 10
    POLL_MS = 400

    def __init__(self):
        super().__init__()
        self._last = ""
        self._clipboard = QApplication.clipboard()
        self._timer = QTimer(self)
        self._timer.setInterval(self.POLL_MS)
        self._timer.timeout.connect(self._check)

    def _check(self):
        try:
            current = self._clipboard.text()
            if (
                current
                and current != self._last
                and len(current.strip()) >= self.MIN_LENGTH
            ):
                self._last = current
                self.text_copied.emit(current.strip())
        except BaseException:
            pass

    def start(self):
        self._timer.start()

    def stop(self):
        self._timer.stop()
