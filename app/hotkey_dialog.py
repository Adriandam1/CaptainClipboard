
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QHBoxLayout
)
from PySide6.QtCore import Qt, QEvent
from PySide6.QtGui import QKeySequence


class HotkeyDialog(QDialog):

    def __init__(self, current_hotkey, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Change Hotkey")
        self.setFixedSize(320, 180)

        self.selected_hotkey = None

        layout = QVBoxLayout(self)

        description = QLabel("Press the key you want to use:")
        layout.addWidget(description)

        self.key_label = QLabel(current_hotkey.upper())
        self.key_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.key_label.setStyleSheet(
            "font-size: 24px; font-weight: bold; padding: 15px;"
        )

        layout.addWidget(self.key_label)

        buttons_layout = QHBoxLayout()

        cancel_button = QPushButton("Cancel")
        cancel_button.clicked.connect(self.reject)

        self.save_button = QPushButton("Save")
        self.save_button.setEnabled(False)
        self.save_button.clicked.connect(self.accept)

        buttons_layout.addWidget(cancel_button)
        buttons_layout.addWidget(self.save_button)

        layout.addLayout(buttons_layout)

        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.installEventFilter(self)

    def showEvent(self, event):
        super().showEvent(event)
        self.setFocus()

    def eventFilter(self, obj, event):

        if event.type() == QEvent.Type.KeyPress:

            key = event.key()

            if key in (
                Qt.Key.Key_unknown,
                Qt.Key.Key_Control,
                Qt.Key.Key_Shift,
                Qt.Key.Key_Alt,
                Qt.Key.Key_Meta
            ):
                return True

            key_name = QKeySequence(key).toString().lower()
            # traduc
            aliases = {
                "return": "enter",
                "escape": "esc",
                "page up": "page up",
                "page down": "page down"
            }

            key_name = aliases.get(key_name, key_name)

            if key_name:
                self.selected_hotkey = key_name
                self.key_label.setText(key_name.upper())
                self.save_button.setEnabled(True)

            return True

        return super().eventFilter(obj, event)

    def get_hotkey(self):
        return self.selected_hotkey
