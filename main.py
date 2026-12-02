#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single sharp, deadpan excuse for being late to work to
<output_dir>/entry.txt (1-159 chars, one line, no trailing explanation).
"""
import os

EXCUSE = "Sorry I'm late \u2014 I got stuck behind a funeral procession, and it felt rude to overtake the hearse."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars"
    assert "\n" not in text
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
