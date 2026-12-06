#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single-sentence roast of overhyped AI agents (101 characters)
to /output/entry.txt. Pure standard library, no network, no input files.
"""

import os

ROAST = (
    "The AI agent finally works completely unsupervised \u2014 "
    "just as soon as a human supervises it full-time."
)


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything out."""
    if not (1 <= len(text) <= 160):
        raise ValueError(f"roast is {len(text)} chars, must be 1-160")
    if "\n" in text or "\r" in text:
        raise ValueError("roast must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("roast must be exactly one sentence")
    if not text.strip():
        raise ValueError("roast must not be only whitespace")


def main() -> None:
    text = ROAST.strip()
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
