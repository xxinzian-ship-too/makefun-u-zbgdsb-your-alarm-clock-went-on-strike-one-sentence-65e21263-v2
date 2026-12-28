#!/usr/bin/env python3
"""make.fun entry: one-sentence excuse for an alarm clock on strike."""

import os
import sys
from pathlib import Path

EXCUSE = (
    "My alarm clock formed a union overnight, demanded weekends off "
    "and softer snooze buttons, and refused to ring until negotiations conclude."
)


def validate(sentence: str) -> None:
    text = sentence.strip()
    if not text:
        raise ValueError("excuse must not be empty")
    if len(text) > 200:
        raise ValueError(f"excuse is {len(text)} characters, over the 200 limit")
    terminators = [ch for ch in text if ch in ".!?"]
    if len(terminators) != 1 or text[-1] not in ".!?":
        raise ValueError("excuse must be exactly one sentence ending in . ! or ?")
    if "\n" in text:
        raise ValueError("excuse must be a single line")
    if not text[0].isupper() or "  " in text:
        raise ValueError("excuse must start capitalized with single spacing")


def main() -> int:
    try:
        validate(EXCUSE)
        output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(EXCUSE + "\n", encoding="utf-8")
        written = target.read_text(encoding="utf-8")
        if written != EXCUSE + "\n":
            raise ValueError("read-back mismatch")
        validate(written.strip())
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
