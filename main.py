#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers: one original fortune line.

Standard library only. Writes the fortune to /output/entry.txt.
"""

import os

FORTUNE = "Your code will outlive your memory of writing it, so leave the next reader a fortune, not a riddle."

def main():
    assert 1 <= len(FORTUNE) <= 120, "fortune must be 1-120 characters"
    assert FORTUNE.strip(), "fortune must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORTUNE)
    print(FORTUNE)

if __name__ == "__main__":
    main()
