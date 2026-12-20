#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence (1-240 chars) stating the backup plan for when
the Wi-Fi dies completely, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: no network, no randomness, no input.
"""

import os

SENTENCE = (
    "My backup plan is simple: restart the router, light a candle for it, "
    "and if it still won't blink, make the youngest person perform memes "
    "from memory."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    assert SENTENCE.endswith(".")
    assert SENTENCE.count(".") == 1, "exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)
    print(f"{len(SENTENCE)} chars, one sentence")


if __name__ == "__main__":
    main()
