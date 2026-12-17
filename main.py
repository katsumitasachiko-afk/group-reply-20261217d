#!/usr/bin/env python3
"""Deterministic entry writer for the-one-reply-that-ends-any-group.

Writes exactly one group-chat reply message to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to /output). Stdlib only, no randomness,
no network, no clock dependence: two runs produce byte-identical output.
"""

import os

ENTRY = (
    "I muted this chat days ago. "
    "There are 500 unread messages, and every one of you lost an argument to Do Not Disturb."
)

GATE_WORDS = 25
TARGET_LOW = 19  # 0.75 x 25 = 18.75
TARGET_HIGH = 24  # 0.98 x 25 = 24.5


def build() -> str:
    """Return the single reply message, verbatim and final (Force_Last)."""
    return ENTRY


def main() -> None:
    text = build().strip()
    words = len(text.split())
    chars = len(text)

    # Gate assertion: 25 words maximum.
    assert words <= GATE_WORDS, "gate violated: %d words > %d" % (words, GATE_WORDS)
    # Target band assertion: 0.75x-0.98x of the gate -> 19-24 words.
    assert TARGET_LOW <= words <= TARGET_HIGH, (
        "outside target band: %d words (need %d-%d)" % (words, TARGET_LOW, TARGET_HIGH)
    )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")

    print("entry.txt written to %s" % path)
    print("chars=%d words=%d" % (chars, words))
    print(text)


if __name__ == "__main__":
    main()
