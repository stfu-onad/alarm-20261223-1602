"""Alarm clock excuse: one funny line in the clock's own voice.

Writes a single deterministic line to /output/entry.txt: the
guilty alarm clock explaining why it never woke its owner.
"""

import os

TEXT = (
    "I did ring at 7:00. You slapped me silent in your sleep, "
    "so I hit snooze on myself too \u2014 solidarity, boss."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
