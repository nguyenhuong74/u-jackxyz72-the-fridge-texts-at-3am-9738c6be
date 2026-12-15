#!/usr/bin/env python3
"""Write a single fridge text message to /output/entry.txt."""

import os

ENTRY = (
    "u up? fourth visit, nothing taken, cheese still unwrapped. "
    "are we in a situationship or do you just like my light?"
)
OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(text):
    """Return text unchanged if it satisfies the entry gate, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(text)}"
        )
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)
    print(f"({len(entry)} characters -> {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
