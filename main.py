"""Funniest One-Line Programmer Horoscope.

Writes a single one-line programmer horoscope to /output/entry.txt
(and prints it). Python standard library only.
"""

import os

ENTRY = (
    "This week, Mercury in retrograde means the ticket you sized at two "
    "hours will outlive your sprint, your manager, and your will to live."
)

# The gate counts every character in /output/entry.txt, so the file holds
# exactly the line above: no trailing newline, no extra whitespace.


def main() -> None:
    if not 1 <= len(ENTRY) <= 159:
        raise SystemExit(f"entry must be 1-159 chars, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
