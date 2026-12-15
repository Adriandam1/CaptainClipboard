
from PySide6.QtWidgets import (
    QSystemTrayIcon,
    QMenu,
    QApplication,
    QStyle
)
from PySide6.QtGui import QAction

from app.hotkey_dialog import HotkeyDialog
from app.config import save_config
from pathlib import Path
from PySide6.QtGui import QAction, QIcon


class TrayApp:

    def __init__(self, config, hotkey_manager):
        self.tray = QSystemTrayIcon()
        self.config = config
        self.hotkey_manager = hotkey_manager

        icon_path = (
                Path(__file__).resolve().parent.parent
                / "resources"
                / "CaptainClipboard.ico"
        )
        icon = QIcon(str(icon_path))

        self.tray.setIcon(icon)
        self.tray.setToolTip("Captain Clipboard")

        self.menu = QMenu()

        version_action = QAction(
            "Captain Clipboard v1.0.0", self.menu
        )
        version_action.setEnabled(False)
        self.menu.addAction(version_action)

        self.menu.addSeparator()

        check_updates_action = QAction(
            "Check for updates", self.menu
        )
        check_updates_action.setEnabled(False)
        self.menu.addAction(check_updates_action)

        update_action = QAction("Update now", self.menu)
        update_action.setEnabled(False)
        self.menu.addAction(update_action)

        self.menu.addSeparator()

        self.hotkey_action = QAction(
            f"Change Hotkey ({self.config['hotkey'].upper()})",
            self.menu
        )
        self.hotkey_action.triggered.connect(
            self.change_hotkey
        )
        self.menu.addAction(self.hotkey_action)

        self.menu.addSeparator()

        exit_action = QAction("Exit", self.menu)
        exit_action.triggered.connect(self.exit_app)
        self.menu.addAction(exit_action)

        self.tray.setContextMenu(self.menu)
        self.tray.show()

    def change_hotkey(self):

        current_hotkey = self.config["hotkey"]

        self.hotkey_manager.stop()

        dialog = HotkeyDialog(current_hotkey)

        if dialog.exec():

            new_hotkey = dialog.get_hotkey()

            if new_hotkey:
                try:
                    self.hotkey_manager.set_hotkey(new_hotkey)

                    self.config["hotkey"] = new_hotkey
                    save_config(self.config)

                    self.hotkey_action.setText(
                        f"Change Hotkey ({new_hotkey.upper()})"
                    )

                except Exception as error:
                    print(f"Could not register hotkey: {error}")

                    self.hotkey_manager.set_hotkey(
                        current_hotkey
                    )

            else:
                self.hotkey_manager.set_hotkey(current_hotkey)

        else:
            # Restarar la anterior si cancelo
            self.hotkey_manager.set_hotkey(current_hotkey)

    def exit_app(self):
        self.hotkey_manager.stop()
        self.tray.hide()
        QApplication.quit()
