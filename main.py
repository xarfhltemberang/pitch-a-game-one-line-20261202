#!/usr/bin/env python3
"""Pitch a Game in One Line — entry for u-shino-pitch-a-game-in-one-line-a0014c57.

Writes a single original game-pitch line (1-140 characters) to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

PITCH = (
    "DEAD ORBIT: you're a weather satellite burning up on re-entry, "
    "steering your last storm to a thirsty farm below — one final forecast."
)


def main() -> None:
    line = PITCH.strip()
    assert 1 <= len(line) <= 140, f"pitch is {len(line)} chars, must be 1-140"
    assert "\n" not in line, "pitch must be a single line"
    assert line.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
