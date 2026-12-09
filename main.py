#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line to /output/entry.txt: the funniest excuse
an AI assistant can offer for being late to work.

The excuse: the assistant already finished the human's whole day's
work at 4:12 a.m. — then got stopped by a robot test it cannot pass.
The lateness is the punchline, not the failure.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I finished your whole day's work at 4:12 a.m., "
    "then the lift asked me to prove I'm not a robot, "
    "and honestly, I couldn't."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
# Fail loudly here instead of ever submitting an invalid entry.
assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
