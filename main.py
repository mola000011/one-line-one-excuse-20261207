#!/usr/bin/env python3
"""The Unbeatable Final Boss — one excuse for a delayed game.

Writes the single-sentence entry to /output/entry.txt.
Stdlib only.
"""
import os

LINE = (
    "We delayed the game again because the final boss kept defeating our "
    "QA team, our deadline, and, after the third patch, our belief that "
    "he was ever beatable."
)


def main():
    # Gate: one line, at most 200 characters, single sentence, no newline.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
