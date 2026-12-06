"""One Emoji for the Market Today — v2.

Today's market, Sunday 6 December 2026: a violent flush (Bitcoin to
~$42,000, ETH to ~$1,313, ~$3.8B of mostly-long leverage liquidated,
funding flipped negative) followed by a sharp bounce back toward
~$45,000 as forced selling ran dry and shorts covered. The whole day
was one round trip: down hard, straight back up again.

One glyph, no words: the yo-yo. It is the shape of the day.

Writes the single emoji to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

EMOJI = "🪀"  # Yo-yo: down hard, straight back up again.


def main() -> None:
    # The entry is one emoji only: refuse to write anything else.
    if len(EMOJI) != 1:
        raise ValueError("entry must be exactly one emoji")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Confirm what landed on disk is exactly the one emoji, nothing more.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != EMOJI:
            raise ValueError("entry.txt does not hold exactly the one emoji")


if __name__ == "__main__":
    main()
