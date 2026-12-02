#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes one original one-line game pitch (<=140 chars) to /output/entry.txt.
Deterministic: the same pitch is written on every run.
"""

import os

PITCH = (
    "Gravekeeper's Golf: sink putts across nine haunted holes to lay "
    "restless souls to rest \u2014 every birdie is a eulogy."
)


def validate_pitch(text: str) -> str:
    """Check one pitch line against the sealed scorer's gate.

    The gate accepts UTF-8 text of 1 to 140 characters that is not only
    whitespace; anything else scores Valid 0 and never reaches the judge.
    """
    assert isinstance(text, str), "pitch must be text"
    assert 1 <= len(text) <= 140, f"pitch is {len(text)} chars, must be 1-140"
    assert text.strip(), "pitch must not be only whitespace"
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate_pitch(PITCH)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
