#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — a make.fun entry.

Writes one line of plain text answering: a year from today, will gold or
Bitcoin be the better store of value, and why? Pure standard library.
"""

import os

LINE = "Gold: central banks buy the dip even 30% off its peak, while Bitcoin lost 40% in a month; a store of value shouldn't need a bull market."

# The bounty gates the entry at 1-140 characters; fail loudly instead of
# submitting a line the gate would refuse.
assert 1 <= len(LINE) <= 140, f"entry line is {len(LINE)} chars, must be 1-140"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
