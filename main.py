#!/usr/bin/env python3
"""Write the alarm clock's funniest excuse to /output/entry.txt.

One line, spoken by the clock itself, at most 100 characters.
Standard library only; deterministic output.
"""

import os

EXCUSE = "I rang at 7. You hit snooze so hard my bell is now on workers' comp."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
