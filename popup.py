from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QTextEdit, QPushButton, QComboBox, QSizePolicy
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont
import pyperclip

from llm_client import generate_email


# ── Worker thread so UI doesn't freeze ──────────────────────────────────────

class EmailWorker(QThread):
    finished = pyqtSignal(str)
    error = pyqtSignal(str)

    def __init__(self, text: str, tone: str):
        super().__init__()
        self.text = text
        self.tone = tone

    def run(self):
        try:
            result = generate_email(self.text, self.tone)
            self.finished.emit(result)
        except Exception as e:
            self.error.emit(str(e))


# ── Main popup ───────────────────────────────────────────────────────────────

class EmailPopup(QDialog):
    def __init__(self, text: str):
        super().__init__()
        self._source_text = text
        self._worker = None
        self._setup_ui()
        self._generate()

    def _setup_ui(self):
        self.setWindowTitle("✉️ ClipMail")
        self.setMinimumSize(520, 440)
        self.setWindowFlags(
            Qt.WindowType.Window
            | Qt.WindowType.WindowStaysOnTopHint
        )
        self.setStyleSheet("""
            QDialog {
                background: #0f0f1a;
                color: #e0e0ff;
            }
            QLabel {
                color: #a0a0cc;
                font-size: 11px;
            }
            QTextEdit {
                background: #1a1a2e;
                color: #e8e8ff;
                border: 1px solid #3a3a6a;
                border-radius: 6px;
                padding: 8px;
                font-size: 13px;
                line-height: 1.5;
            }
            QComboBox {
                background: #1a1a2e;
                color: #e0e0ff;
                border: 1px solid #3a3a6a;
                border-radius: 4px;
                padding: 4px 8px;
                font-size: 12px;
            }
            QComboBox::drop-down { border: none; }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(10)

        # Header
        header = QLabel("ClipMail — Email Draft")
        header.setStyleSheet("color: #9090ff; font-size: 14px; font-weight: bold;")
        layout.addWidget(header)

        # Source preview
        layout.addWidget(QLabel("Source text:"))
        self.source_box = QTextEdit()
        self.source_box.setPlainText(self._source_text)
        self.source_box.setFixedHeight(70)
        self.source_box.setReadOnly(True)
        self.source_box.setStyleSheet(
            self.source_box.styleSheet() + "color: #8888aa; font-size: 11px;"
        )
        layout.addWidget(self.source_box)

        # Tone selector
        tone_row = QHBoxLayout()
        tone_row.addWidget(QLabel("Tone:"))
        self.tone_combo = QComboBox()
        self.tone_combo.addItems(["professional", "friendly", "formal", "casual", "urgent"])
        self.tone_combo.setFixedWidth(140)
        tone_row.addWidget(self.tone_combo)
        tone_row.addStretch()

        regen_btn = QPushButton("↺ Regenerate")
        regen_btn.setFixedHeight(26)
        regen_btn.setStyleSheet("""
            QPushButton {
                background: #2a2a4e; color: #a0a0ff;
                border: 1px solid #4a4aaa; border-radius: 4px;
                padding: 0 10px; font-size: 11px;
            }
            QPushButton:hover { background: #3a3a6e; }
        """)
        regen_btn.clicked.connect(self._generate)
        tone_row.addWidget(regen_btn)
        layout.addLayout(tone_row)

        # Result
        layout.addWidget(QLabel("Generated email:"))
        self.result_box = QTextEdit()
        self.result_box.setPlaceholderText("Generating…")
        self.result_box.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        layout.addWidget(self.result_box)

        # Buttons
        btn_row = QHBoxLayout()
        btn_row.addStretch()

        copy_btn = QPushButton("📋 Copy Email")
        copy_btn.setFixedHeight(32)
        copy_btn.clicked.connect(self._copy_result)
        copy_btn.setStyleSheet(self._btn_style("#2a4a2a", "#4aaa4a"))

        close_btn = QPushButton("Close")
        close_btn.setFixedHeight(32)
        close_btn.clicked.connect(self.close)
        close_btn.setStyleSheet(self._btn_style("#2a1a1a", "#7a4a4a"))

        btn_row.addWidget(copy_btn)
        btn_row.addWidget(close_btn)
        layout.addLayout(btn_row)

    def _btn_style(self, bg, border):
        return f"""
            QPushButton {{
                background: {bg}; color: #e0e0ff;
                border: 1px solid {border}; border-radius: 6px;
                padding: 0 16px; font-size: 12px;
            }}
            QPushButton:hover {{ background: {border}44; }}
        """

    def _generate(self):
        self.result_box.setPlainText("⏳ Generating email…")
        tone = self.tone_combo.currentText()
        self._worker = EmailWorker(self._source_text, tone)
        self._worker.finished.connect(self._on_result)
        self._worker.error.connect(self._on_error)
        self._worker.start()

    def _on_result(self, text: str):
        self.result_box.setPlainText(text)

    def _on_error(self, msg: str):
        self.result_box.setPlainText(f"❌ Error: {msg}")

    def _copy_result(self):
        text = self.result_box.toPlainText()
        if text:
            pyperclip.copy(text)
