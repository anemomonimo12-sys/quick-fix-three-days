#!/usr/bin/env python3
"""Quick Fix, Three Days Later — entry program.

Writes the entry text to /output/entry.txt. Standard library only,
no network and no randomness, so every run is byte-identical.
"""

import os

ENTRY = 'Quick update: that 10-minute date fix is shipped! It only needed a new database, 14 migrations, and teaching three services what Tuesday means.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
