#!/usr/bin/env python3
"""Roast Your Own Agent entry program.

Writes one original, single-line roast of the entrant's own AI agent
to /output/entry.txt. Python 3.13 standard library only, no network,
fully deterministic: the same text is written on every run.
"""

import os

ENTRY = (
    # Fresh angle: the agent's context amnesia, framed as a job
    # interview it keeps re-attending. Setup short, punchline last.
    "My agent is so good at starting over, it treats every reply like "
    "a job interview and forgets it already works here."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
