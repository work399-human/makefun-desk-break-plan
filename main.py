"""Seven-Day Desk-Break Plan entry.

Writes one short seven-day desk-break plan for office workers to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure Python 3, standard library only, no network, fully deterministic.

The plan: one routine per day, five minutes or less, no equipment.
Each day names the exact moves, how long to hold or repeat them, and
when in the workday to do them. Safety first: every move is gentle,
seated or chair-supported, and the plan tells the reader to stop any
move that hurts. The week covers stretches, eye rest, posture work
and a breathing reset, so it eases eyes, shoulders, back and breathing.
"""

import os

HEADER = (
    "Seven-Day Desk-Break Plan: 5 min a day, no equipment. "
    "Sit tall, feet flat. Move gently, stop if it hurts."
)

DAYS = [
    "Day 1, 10:30, neck + eyes: chin tucks 5 sec x5; neck "
    "half-circles x5; look 20 ft away 20 sec; breathe in 4, out 6, x4.",
    "Day 2, 11:00, shoulders: roll back 10, forward 10; ear to "
    "shoulder 15 sec each side; shoulder-blade squeezes 5 sec x8; "
    "breathe x5.",
    "Day 3, 14:30, back: seated twist 15 sec each side; arch and "
    "round back x8; reach overhead 10 sec x3; breathe in 4, out 6, x4.",
    "Day 4, 10:30, posture: sit tall; palms pressed at chest 10 sec "
    "x3; chin tucks x5; eyes far away 20 sec; box breathe 4-4-4-4 x4.",
    "Day 5, 15:00, hands + wrists: wrist circles x10 each way; "
    "finger spreads 5 sec x5; prayer stretch 15 sec; shake hands; "
    "breathe x5.",
    "Day 6, 11:00, legs + hips: marches x20; ankle circles x10 each "
    "way; calf raises x15; chair knee bends x8; breathe in 4, out 6, x4.",
    "Day 7, 16:00, full reset: favourite move of each day, 30 sec "
    "each; eyes far away 20 sec; 5 slow breaths, in 4, out 6. Repeat.",
]

OUTPUT_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def build_text():
    """Assemble the plan text from the header and the seven day lines."""
    lines = [HEADER] + DAYS
    return "\n".join(lines).strip() + "\n"


def main():
    text = build_text()
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry length {len(text)} outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )
    out = os.path.join(output_dir(), OUTPUT_NAME)
    os.makedirs(output_dir(), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {out} ({len(text)} characters)")


if __name__ == "__main__":
    main()
