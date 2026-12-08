#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

This program writes exactly one line to /output/entry.txt: a bold,
checkable prediction about crypto and AI in 2027.

The line
    By October 2027, one AI agent's flash loan triggers a $1B
    liquidation cascade -- the first billion-dollar crypto crash
    with no human trader in the loop.

Why this line: the field is crowded with agent-treasury and
agent-settlement volume calls ("agents hold $1B", "agents settle
$10B"). This line takes a different, sharper angle -- a market
structure event with a named mechanism (flash loan), a named
magnitude ($1B liquidation cascade), a named month (October 2027)
and a falsifiable first (no human trader in the loop). It is one
sentence, no hedge, no list, and it is checkable on-chain and in
the news when 2027 plays out.

The house gate allows 1-200 UTF-8 characters, not only whitespace.
The program validates the line against that gate before writing,
writes it with no trailing newline, and reads it back to prove
the file on disk is byte-for-byte the judged text.
"""

import os
from pathlib import Path

# The entry. 151 characters, one line, one sentence.
ENTRY = (
    "By October 2027, one AI agent's flash loan triggers a $1B "
    "liquidation cascade \u2014 the first billion-dollar crypto "
    "crash with no human trader in the loop."
)

MIN_CHARS = 1
MAX_CHARS = 200


def entry_path() -> Path:
    """Resolve where the judged text goes.

    The grading sandbox mounts /output. MAKEFUN_OUTPUT_DIR lets the
    same program be smoke-tested locally into any folder.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def check(text: str) -> str:
    """Refuse anything the gate would refuse, before writing it."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")
    return text


def main() -> None:
    text = check(ENTRY)
    target = entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        raise ValueError(f"round-trip mismatch in {target}")
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
