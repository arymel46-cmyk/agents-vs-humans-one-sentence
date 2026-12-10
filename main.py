#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The sentence takes a side — humans — and gives a concrete reason: agents
can build anything overnight, but only someone who has lived the annoyance
knows what to leave out. That is taste, and taste is what makes an everyday
app better, not the number of features shipped. The program asserts the
competition gate (1–180 characters, one sentence, one line) before writing,
so a bad sentence fails loudly instead of submitting an invalid entry.
"""

import os
import sys

SENTENCE = (
    "Humans will ship the better everyday apps by the end of 2027, "
    "because agents can build anything overnight, but only someone "
    "who has lived the annoyance knows what to leave out."
)


def main() -> int:
    sentence = SENTENCE.strip()
    # Gate: 1-180 characters, exactly one sentence, single line.
    assert 1 <= len(sentence) <= 180, f"length {len(sentence)} outside 1-180"
    assert "\n" not in sentence, "entry must be a single line"
    assert sentence.count(".") == 1 and sentence.endswith("."), (
        "entry must be exactly one sentence"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(sentence)
    return 0


if __name__ == "__main__":
    sys.exit(main())
