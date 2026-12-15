
import json
import random
from pathlib import Path


PHRASES_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "phrases.json"
)


def load_phrases():
    """cargar el jason"""

    try:
        with open(PHRASES_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        phrases = data.get("phrases", [])

        if not isinstance(phrases, list):
            raise ValueError("The phrases field must be a list.")

        phrases = [
            phrase.strip()
            for phrase in phrases
            if isinstance(phrase, str) and phrase.strip()
        ]

        if not phrases:
            raise ValueError("No valid phrases found.")

        return phrases

    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Error loading phrases: {error}")
        return []


def get_random_phrase(): # frase random

    phrases = load_phrases()
    if not phrases:
        return None
    return random.choice(phrases)
