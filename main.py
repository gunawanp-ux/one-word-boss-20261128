#!/usr/bin/env python3
"""One Word for the Boss — entry writer.

Writes exactly one word describing the boss to /output/entry.txt.

The word: "Delegator".

Why this word: a boss's most recognisable habit is handing every task
to someone else while keeping the credit. "Delegator" names that habit
in a single everyday word — the kind a colleague repeats at lunch
because it lands on its own, with no caption needed. It travels, too:
a kitchen, a warehouse or an office all have one.

The competition gate requires UTF-8 text of 1 to 30 characters, not
only white space, so the writer asserts those limits before writing.
Run with --validate to check the word against the gate without
writing the file.
"""

import argparse
import os
import sys

WORD = "Delegator"
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 30


def validate(word: str) -> list[str]:
    """Return a list of gate violations for *word* (empty means valid)."""
    problems: list[str] = []
    if not (MIN_CHARS <= len(word) <= MAX_CHARS):
        problems.append(
            f"length {len(word)} is outside {MIN_CHARS}-{MAX_CHARS} characters"
        )
    if not word.strip():
        problems.append("word is only white space")
    if word.strip() != word:
        problems.append("word has leading or trailing white space")
    if any(ch.isspace() for ch in word):
        problems.append("word contains white space; it must be a single word")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--validate",
        action="store_true",
        help="check the word against the gate and exit without writing",
    )
    args = parser.parse_args(argv)

    problems = validate(WORD)
    assert not problems, f"entry fails the gate: {'; '.join(problems)}"

    if args.validate:
        print(f"Valid: {WORD!r} ({len(WORD)} chars, single word)")
        return 0

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)
    print(f"Wrote {WORD!r} ({len(WORD)} chars) to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
