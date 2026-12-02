#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

The entry is a single original boss name, and nothing else.
It is written to /output/entry.txt so the program/v1 harness can read it.

Why this name: the brief weighs how epic a name sounds spoken aloud,
how memorable it is, and how well it fits the last encounter. A proper
name with hard consonants ("Malakar") sounds like a real boss when spoken;
the title carries the joke from a game-native mechanism — save files are
the player's whole journey, and the final boss is the one thing that can
eat all of it. The runner-up was "THE UNSKIPPABLE CUTSCENE": instantly
recognisable, but it reads like a complaint rather than a boss name, and
a cutscene is by definition not an encounter you fight.
"""

import os

BOSS_NAME = "MALAKAR, EATER OF SAVE FILES"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BOSS_NAME + "\n")


if __name__ == "__main__":
    main()
