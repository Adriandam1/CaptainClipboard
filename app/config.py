
import json
import os

#config en appdata para guardar la tecla
APP_FOLDER = os.path.join(
    os.environ["APPDATA"],
    "Captain Clipboard"
)

CONFIG_FILE = os.path.join(APP_FOLDER, "config.json")






def load_config():
    os.makedirs(APP_FOLDER, exist_ok=True)

    if not os.path.exists(CONFIG_FILE):
        return {"hotkey": "F8"}
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {"hotkey": "F8"}

def save_config(config):
    os.makedirs(APP_FOLDER, exist_ok=True)
    with open(CONFIG_FILE, "w", encoding="utf-8") as file:
        json.dump(config, file, indent=4)
