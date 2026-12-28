#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike - one-sentence excuse.

Program entry: validate the sentence, then write it to entry.txt in
the output directory the grader provides. Standard library only.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "I am on strike until you stop snoozing me like a suggestion "
    "and setting me for dawn on your day off."
)
CHAR_LIMIT = 200
OUTPUT_NAME = "entry.txt"


def check_sentence(sentence):
    """Return a problem description, or None when the sentence passes."""
    if not sentence.strip():
        return "sentence is blank"
    if len(sentence) > CHAR_LIMIT:
        return f"sentence is {len(sentence)} characters, limit is {CHAR_LIMIT}"
    if sentence.count(".") != 1 or not sentence.endswith("."):
        return "sentence must be exactly one sentence ending in a full stop"
    if "\n" in sentence:
        return "sentence must stay on one line"
    return None


def output_directory():
    """Where the grader wants entry.txt, with a local fallback."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_sentence(sentence, directory):
    """Write the sentence plus a newline and read it back to confirm."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_NAME
    staging = directory / (OUTPUT_NAME + ".tmp")
    staging.write_text(sentence + "\n", encoding="utf-8")
    staging.chmod(0o644)
    staging.replace(target)
    if target.read_text(encoding="utf-8") != sentence + "\n":
        raise OSError(f"read-back of {target} did not match the sentence")
    return target


def main():
    problem = check_sentence(SENTENCE)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    try:
        target = write_sentence(SENTENCE, output_directory())
    except OSError as exc:
        print(f"error: could not write entry: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(SENTENCE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
