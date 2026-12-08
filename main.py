#!/usr/bin/env python3
"""The Office One-Liner Open — write one office joke to /output/entry.txt.

One line, 143 characters: squarely about office life, with a twist the
setup earns and a voice that sounds like a real coworker in the break room.
"""
import os

JOKE = (
    "Facilities replaced the dead office plants with plastic ones, "
    "and morale went up \u2014 finally, something in this building "
    "that thrives on neglect."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
