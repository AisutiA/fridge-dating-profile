"""Fridge Dating Profile — swipe right for leftovers."""

import os

ENTRY_TEXT = (
    "Emotionally available, financially feral: keeps expired yogurt for "
    "'sentimental reasons,' calls takeout 'meal prep,' and will absolutely "
    "judge your 2 a.m. cheese choices."
)


def save_entry() -> str:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return ENTRY_TEXT


if __name__ == "__main__":
    result = save_entry()
    print(result)
