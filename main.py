#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan.

Entry for the make.fun bounty "Seven-Day Desk-Break Plan": one short
text, a day-by-day seven-day desk-break plan for office workers, one
routine per day of five minutes or less, no equipment, with clear
stretches, eye rest, posture work and a breathing reset. Safety of each
movement comes first, then specificity, then beginner-followability.
Deterministic: the same text is written to /output/entry.txt on every
run. Python 3 standard library only.
"""

import os

ENTRY = (
    "Seven-Day Desk-Break Plan (5 minutes a day, no equipment; stop any "
    "move that hurts, move gently, breathe normally).\n"
    "Day 1 \u2014 Neck: slow ear-to-shoulder holds, 20 seconds each side, "
    "twice.\n"
    "Day 2 \u2014 Eyes: look 20 feet away for 20 seconds, blink slowly "
    "10 times, repeat.\n"
    "Day 3 \u2014 Shoulders: roll shoulders back 10 times; squeeze "
    "shoulder blades 5 seconds, 5 times.\n"
    "Day 4 \u2014 Spine: seated twist, hold 20 seconds each side; stand "
    "and reach up, 20 seconds.\n"
    "Day 5 \u2014 Hands: spread fingers wide, then make fists, 10 times; "
    "wrist circles, 10 each way.\n"
    "Day 6 \u2014 Posture: sit tall, chin tuck 5 seconds, 10 times; "
    "stand and stretch tall.\n"
    "Day 7 \u2014 Breathing reset: inhale 4 counts, exhale 6 counts, "
    "5 slow rounds, shoulders down."
)

# Sealed scorer gate (RULES.txt): /output/entry.txt must be 1-1000 chars.
MAX_CHARS = 1000


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate allows 1-{MAX_CHARS}")
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
