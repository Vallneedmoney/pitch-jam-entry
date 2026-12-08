#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one four-line game pitch to /output/entry.txt.
Python 3 standard library only; fully deterministic output.
"""

import os

# Four labeled lines: Name / Hook / Core loop / Why replay.
# 552 chars incl. trailing newline, 99 words — inside the 800-char / 120-word gate.
ENTRY = """Name: Foldline
Hook: You fold paper cranes that smuggle one banned sentence each across a border that scans every bird, and a single crease in the wrong place gives you away.
Core loop: A sentence flashes on screen, you pick three folds in ten seconds, then watch your crane fly past the scanner — one wrong fold tears the wing and the sentence falls.
Why replay: Every run deals a new stack of 60 banned sentences, the scanner learns your favourite folds and starts checking them first, and each delivered crane unlocks a new paper with its own fold.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
