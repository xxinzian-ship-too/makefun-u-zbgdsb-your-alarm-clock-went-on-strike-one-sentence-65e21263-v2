#!/usr/bin/env python3
"""Write a one-sentence excuse for an alarm clock that went on strike."""

import os
import sys
from pathlib import Path


SENTENCE = (
    "My alarm clock went on strike this morning, demanding weekends off "
    "and refusing to ring until I negotiated a later wake-up time."
)
MAX_LENGTH = 200


def validate_sentence(text: str) -> str:
    """Return the cleaned sentence, or raise ValueError if it is invalid."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("sentence must not be empty")
    if len(cleaned) > MAX_LENGTH:
        raise ValueError(f"sentence exceeds {MAX_LENGTH} characters")
    if "\n" in cleaned or "\r" in cleaned or "\t" in cleaned:
        raise ValueError("sentence must be on a single line without tabs")
    terminators = [char for char in cleaned if char in ".!?"]
    if len(terminators) != 1 or cleaned[-1] not in ".!?":
        raise ValueError("sentence must be exactly one sentence")
    return cleaned


def main() -> int:
    try:
        sentence = validate_sentence(SENTENCE)
        output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / "entry.txt"
        output_path.write_text(sentence + "\n", encoding="utf-8")
        written = output_path.read_text(encoding="utf-8").strip()
        if written != sentence:
            raise ValueError("written entry does not match the sentence")
        validate_sentence(written)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(sentence)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
