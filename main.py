#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes a single original office-life joke (one sentence, 1-199 characters)
to /output/entry.txt. The joke is validated before writing: it must be
exactly one sentence (a single terminal period) and 1-199 characters,
matching the competition's gate.
"""

import os

JOKE = (
    "Someone labelled their lunch 'DO NOT TOUCH' in the office fridge, "
    "so naturally it's been there since February \u2014 it's now the "
    "longest-serving employee in the building."
)


def validate(joke: str) -> None:
    """Enforce the competition gate: one sentence, 1-199 chars, non-blank."""
    if not joke.strip():
        raise ValueError("joke must not be blank")
    if not 1 <= len(joke) <= 199:
        raise ValueError(f"joke is {len(joke)} characters, must be 1-199")
    if joke.count(".") != 1 or not joke.endswith("."):
        raise ValueError("joke must be exactly one sentence")


def main() -> None:
    validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
