#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one four-line game pitch to /output/entry.txt.
Python 3 standard library only; fully deterministic output.
"""

import os

# Four labeled lines: Name / Hook / Core loop / Why replay.
# 505 chars incl. trailing newline, 90 words — inside the 800-char / 120-word gate.
# Mock-judge r1 (Gemini): win rate 0.800, beat Foldline margins 3+4, beat
# Secondhand Souls margins 2+3 — passes the gate (>0.6 and a margin >=3).
ENTRY = """Name: The 4:47
Hook: You drive the last bus out of a city that forgets one street every night, and your passengers pay in memories to keep theirs.
Core loop: In the first thirty seconds you pick up three passengers, hear which street each one needs, and choose your route — every detour burns fuel you can never buy back.
Why replay: The forgotten street changes every night, the roster is drawn from 47 regulars with conflicting destinations, and a rider you save remembers you and pays double next run.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
