#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes exactly one line — a cat complaining about its human — to
/output/entry.txt, after checking it against the bounty gate:
UTF-8 text, exactly one line, 1 to 140 characters, not only whitespace.

The joke: the cat's most humiliating moment became its human's content,
and the cat's grievance is not the fall — it's the unpaid royalties.
One voice, one grievance, punch on the last phrase.
"""

import os
import sys

# The entry: one line, in a cat's voice, complaining about its human.
LINE = "My human filmed me falling off the couch, posted it, and now strangers laugh at me while I get zero percent of the ad revenue."


def main() -> int:
    text = LINE.strip()
    if not text:
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be exactly one line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 140:
        print(f"entry is {len(text)} characters, gate is 1-140", file=sys.stderr)
        return 1
    text.encode("utf-8")  # gate requires UTF-8 text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    # Post-write check by size only: file must hold the text plus newline.
    expected = len(text.encode("utf-8")) + 1
    actual = os.path.getsize("/output/entry.txt")
    if actual != expected:
        print(f"wrote {actual} bytes, expected {expected}", file=sys.stderr)
        return 1
    print(f"entry: {len(text)} chars, 1 line", file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
