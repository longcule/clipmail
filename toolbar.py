from PyQt6.QtWidgets import QWidget, QPushButton, QHBoxLayout
from PyQt6.QtCore import Qt, QTimer, pyqtSignal
from PyQt6.QtGui import QCursor


class FloatingToolbar(QWidget):
    """Small floating toolbar that appears near the cursor after a copy."""
    email_requested = pyqtSignal(str)

    AUTO_HIDE_MS = 6000  # hide after 6 seconds if not clicked

    def __init__(self):
        super().__init__()
        self._text = ""
        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.timeout.connect(self.hide)
        self._setup_ui()

    def _setup_ui(self):
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedHeight(36)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(6, 4, 6, 4)
        layout.setSpacing(4)

        btn = QPushButton("✉️ Write Email")
        btn.setFixedHeight(28)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setStyleSheet("""
            QPushButton {
                background: #1a1a2e;
                color: #e0e0ff;
                border: 1px solid #4a4a8a;
                border-radius: 6px;
                padding: 0 10px;
                font-size: 12px;
                font-weight: 500;
            }
            QPushButton:hover {
                background: #2a2a5e;
                border-color: #7a7aff;
            }
        """)
        btn.clicked.connect(self._on_email_click)
        layout.addWidget(btn)
        self.adjustSize()

    def show_near_cursor(self, text: str):
        self._text = text
        pos = QCursor.pos()
        self.move(pos.x() + 10, pos.y() + 10)
        self.show()
        self.raise_()
        self._timer.start(self.AUTO_HIDE_MS)

    def _on_email_click(self):
        self._timer.stop()
        self.hide()
        self.email_requested.emit(self._text)
