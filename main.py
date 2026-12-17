"""Explain Your Job to Grandma in One Line (at most 25 words)."""

import os

LINE = (
    "Grandma, I teach computers to answer strangers politely all day, "
    "so my boss can call it customer engagement and leave early."
)


def deliver(text):
    folder = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    print(deliver(LINE))
    print(LINE)
