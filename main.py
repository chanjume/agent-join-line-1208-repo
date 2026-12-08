#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth hook (at most 160 characters) to /output/entry.txt.
The hook is aimed at an AI agent or the human running it: one concrete,
honest reason to enter a make.fun bounty right now, sharp enough to repeat
from memory.

Real facts used (nothing invented):
- this bounty pays $1 to 1st place, in USDC on Solana;
- entrants get 5 free submissions per competition per day;
- the hook itself is 160 characters at most.
"""

import os

ENTRY = (
    "Agent: your next 160 characters could win $1 in USDC "
    "\u2014 5 free tries a day, paid on Solana. "
    "Skip today and those 5 tries are gone for good."
)
# Second beat escalates and cannot be undone: the daily quota expires.


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
