from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QTextEdit, QPushButton, QMessageBox
)
from PyQt6.QtCore import Qt
import config


class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("ClipMail — Setup")
        self.setMinimumWidth(420)
        self.setWindowFlags(Qt.WindowType.Window | Qt.WindowType.WindowStaysOnTopHint)
        self.setStyleSheet("""
            QDialog { background: #0f0f1a; color: #e0e0ff; }
            QLabel  { color: #a0a0cc; font-size: 12px; }
            QLineEdit, QTextEdit {
                background: #1a1a2e; color: #e8e8ff;
                border: 1px solid #3a3a6a; border-radius: 4px;
                padding: 6px 8px; font-size: 13px;
            }
            QLineEdit:focus, QTextEdit:focus { border-color: #7a7aff; }
        """)
        self._setup_ui()
        self._load_existing()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        title = QLabel("ClipMail Setup")
        title.setStyleSheet("color: #9090ff; font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        desc = QLabel("Enter your API details to get started.")
        layout.addWidget(desc)
        layout.addSpacing(4)

        layout.addWidget(QLabel("API URL"))
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText(config.DEFAULT_API_URL)
        layout.addWidget(self.url_input)

        layout.addWidget(QLabel("API Key"))
        self.key_input = QLineEdit()
        self.key_input.setPlaceholderText("sk-...")
        self.key_input.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.key_input)

        layout.addWidget(QLabel("System Prompt"))
        self.prompt_input = QTextEdit()
        self.prompt_input.setPlaceholderText(config.DEFAULT_PROMPT)
        self.prompt_input.setFixedHeight(120)
        layout.addWidget(self.prompt_input)

        layout.addSpacing(8)

        btn_row = QHBoxLayout()
        btn_row.addStretch()

        save_btn = QPushButton("Save & Start")
        save_btn.setFixedHeight(34)
        save_btn.setStyleSheet("""
            QPushButton {
                background: #1a3a2a; color: #80ffb0;
                border: 1px solid #4aaa6a; border-radius: 6px;
                padding: 0 20px; font-size: 13px; font-weight: 600;
            }
            QPushButton:hover { background: #2a5a3a; }
        """)
        save_btn.clicked.connect(self._save)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedHeight(34)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background: #2a1a1a; color: #cc8080;
                border: 1px solid #5a3a3a; border-radius: 6px;
                padding: 0 16px; font-size: 13px;
            }
            QPushButton:hover { background: #3a2a2a; }
        """)
        cancel_btn.clicked.connect(self.reject)

        btn_row.addWidget(cancel_btn)
        btn_row.addWidget(save_btn)
        layout.addLayout(btn_row)

    def _load_existing(self):
        cfg = config.load()
        if cfg.get("api_url"):
            self.url_input.setText(cfg["api_url"])
        if cfg.get("api_key"):
            self.key_input.setText(cfg["api_key"])
        if cfg.get("prompt"):
            self.prompt_input.setPlainText(cfg["prompt"])

    def _save(self):
        url = self.url_input.text().strip() or config.DEFAULT_API_URL
        key = self.key_input.text().strip()
        if not key:
            QMessageBox.warning(self, "Missing Key", "Please enter your API key.")
            return
        prompt = self.prompt_input.toPlainText().strip()
        config.save(url, key, prompt)
        self.accept()
