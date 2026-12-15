
import sys
import win32gui
import time
import keyboard
import pyperclip

from PySide6.QtWidgets import QApplication

from app.config import load_config
from app.tray import TrayApp
from app.hotkey import HotkeyManager
from app.phrase_manager import get_random_phrase


def is_warcraft_active():
    window = win32gui.GetForegroundWindow()

    if not window:
        return False

    title = win32gui.GetWindowText(window)

    return title.strip() == "Warcraft III"


def main():
    app = QApplication(sys.argv)

    app.setQuitOnLastWindowClosed(False)

    config = load_config()

    last_used = 0
    cooldown = 1.0

    def on_hotkey_pressed():
        nonlocal last_used

        if not is_warcraft_active():
            return

        current_time = time.monotonic()

        if current_time - last_used < cooldown:
            return

        phrase = get_random_phrase()

        if not phrase:
            return

        previous_clipboard = pyperclip.paste()

        sent = False

        try:
            pyperclip.copy(phrase)

            if not is_warcraft_active():
                return

            keyboard.press_and_release("enter")
            time.sleep(0.05)

            keyboard.press_and_release("ctrl+v")
            time.sleep(0.05)

            keyboard.press_and_release("enter")

            sent = True

            print(f"Sent pirate phrase: {phrase}")

        except Exception as error:
            print(f"error envio de frase: {error}")

        finally:
            time.sleep(0.1)
            pyperclip.copy(previous_clipboard)

            if sent:
                last_used = time.monotonic()

    hotkey_manager = HotkeyManager(
        config["hotkey"],
        on_hotkey_pressed
    )

    tray_app = TrayApp(config, hotkey_manager)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
