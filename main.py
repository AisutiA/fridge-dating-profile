"""Emotionally Available, Financially Feral.

The fridge has seen things. Mostly cheese.
The line is written to /output/entry.txt for the make.fun judge.
"""

from pathlib import Path

LINE = "Emotionally available, financially feral: keeps expired yogurt for 'sentimental reasons,' calls takeout 'meal prep,' and will absolutely judge your 2 a.m. cheese choices."


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
