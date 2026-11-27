#!/usr/bin/env python3
"""The Agent's Uh-Oh — one-word entry writer.

Writes the single word an agent blurts out when it has no idea what
to do, into the output file the competition gate reads.
Standard library only; no network, no extra files.
"""

import os
import sys

# The entry: exactly one word, the honest sound of an agent stalling.
WORD = "uh-oh"

# The gate allows 1 to 99 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 99


def output_path() -> str:
    """Resolve the gate's output file from the environment."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def check_word(word: str) -> None:
    """Refuse anything that is not a single valid word for the gate."""
    if not isinstance(word, str):
        raise TypeError("entry word must be a string")
    if not 1 <= len(word) <= MAX_CHARS:
        raise ValueError(
            f"entry word must be 1-{MAX_CHARS} characters, got {len(word)}"
        )
    if word != word.strip():
        raise ValueError("entry word must not start or end with whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry word must be a single word, no whitespace inside")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in word):
        raise ValueError("entry word must not contain control characters")
    # Round-trip through UTF-8 so an unencodable word fails here, not at the gate.
    word.encode("utf-8")


def main() -> int:
    check_word(WORD)

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)

    # Read it back and confirm byte-for-byte what the gate will see.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != WORD.encode("utf-8"):
        raise RuntimeError(f"read-back mismatch in {path}: {written!r}")

    print(f"wrote {len(written)} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
