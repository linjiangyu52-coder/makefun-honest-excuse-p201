"""The Honest Excuse entry.

Writes one line to /output/entry.txt: the excuse someone gives their
boss for missing a deadline -- honest in a way that is slightly too
honest to be safe, but still funny rather than a complaint.

The joke is the gap every knowledge worker recognises: the task felt
finished because it had been solved mentally days ago, so the week
was spent enjoying the credit while the actual typing never happened.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280

EXCUSE = (
    "Sorry it's late: I did it in my head on Tuesday, felt quietly "
    "proud all week, and only remembered at 4:47 today that my hands "
    "were supposed to type it."
)


def checked(line: str) -> str:
    """Return the line if it is a valid single-line entry, else raise."""
    line = line.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def main() -> None:
    line = checked(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
