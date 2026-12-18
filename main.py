"""Entry for One Line: The Fridge at Midnight.

The program emits one fixed sentence about a midnight fridge raid.
Output lands in entry.txt inside MAKEFUN_OUTPUT_DIR when that
variable is set, and in /output otherwise. The text is written
exactly as composed, with no trailing newline appended.
"""

from os import environ
from pathlib import Path

CHARACTER_LIMIT = 280
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

SCENE_SETTING = "At midnight I opened the fridge for a snack"
FRIDGE_CONTENTS = "and found one egg and three hot sauces"
CLOSING_TWIST = "less a dinner than a cry for help with garnish"
ENTRY_SENTENCE = f"{SCENE_SETTING} {FRIDGE_CONTENTS}, {CLOSING_TWIST}."


def pick_output_path() -> Path:
    chosen_dir = environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(chosen_dir) / OUTPUT_FILENAME


def check_sentence(text: str) -> None:
    if not text.strip():
        raise ValueError("entry sentence must not be blank")
    if len(text) > CHARACTER_LIMIT:
        raise ValueError("entry sentence exceeds the character limit")


def save_entry(destination: Path, text: str) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(text.encode("utf-8"))


def run_entry() -> None:
    check_sentence(ENTRY_SENTENCE)
    save_entry(pick_output_path(), ENTRY_SENTENCE)


if __name__ == '__main__':
    run_entry()
