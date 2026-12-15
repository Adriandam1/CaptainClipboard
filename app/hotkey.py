
import keyboard


class HotkeyManager:

    def __init__(self, hotkey, callback):
        self.callback = callback
        self.hotkey = hotkey
        self.hotkey_id = None
        self.set_hotkey(hotkey)

    def set_hotkey(self, hotkey):
        if self.hotkey_id is not None:
            keyboard.remove_hotkey(self.hotkey_id)

        self.hotkey = hotkey
        self.hotkey_id = keyboard.add_hotkey(
            hotkey,
            self.callback
        )

    def stop(self):
        if self.hotkey_id is not None:
            keyboard.remove_hotkey(self.hotkey_id)
            self.hotkey_id = None
