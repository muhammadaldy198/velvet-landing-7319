#!/usr/bin/env python3
"""Elevator Excuse: the poodle on 3B keeps licking the buttons.

One line of English, first person, the elevator's own excuse for
stopping between floors. Pure standard library.
"""
import os

# The named transgression: 3B's poodle treats the button panel as a
# kissing booth, and the elevator is not consenting. The consequence
# lands in the last word: declined.
LINE = (
    "I stopped between floors because "
    "3B's poodle licks my buttons "
    "and calls it kissing; "
    "I declined."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
