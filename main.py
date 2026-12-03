# Seven-Day Desk-Break Plan
# Writes one short seven-day desk-break plan for office workers to
# /output/entry.txt: one routine per day, five minutes or less, no
# equipment, with stretches, eye rest, posture work and a breathing reset.
# Python 3.13, standard library only, no network, no clock, no randomness:
# the output is byte-identical on every run.

import os
import stat
import sys

# The gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
# not only white space. Refuse to write anything invalid instead of
# shipping a dead entry.
ENTRY_TEXT = (
    "Seven-Day Desk-Break Plan: 5 minutes a day, no equipment, at your desk.\n"
    "\n"
    "Day 1, 10:00 \u2014 Neck: chin tucks x10 (hold 3 s); ear-to-shoulder tilts, "
    "5 each side (hold 5 s); shoulder rolls x10 each way.\n"
    "Day 2, 11:00 \u2014 Eyes: look 20 feet away for 20 s, x5; slow blinks x10; "
    "warm palms over closed eyes, 30 s.\n"
    "Day 3, 13:00 \u2014 Posture: sit tall; chin tucks x10; squeeze shoulder "
    "blades x10 (hold 5 s); gentle seated twist each side (hold 15 s).\n"
    "Day 4, 14:00 \u2014 Arms: small arm circles x10 each way; wrist circles "
    "x10 each way; finger spreads x10; desk chest stretch (hold 20 s).\n"
    "Day 5, 15:00 \u2014 Breathing: box breathing \u2014 in 4 s, hold 4 s, out 4 s, "
    "hold 4 s, x5; slow belly breaths x5, shoulders down.\n"
    "Day 6, 10:30 \u2014 Legs: stand, hold desk; calf raises x10; ankle circles "
    "x10 each foot; gentle side bends, 5 each side.\n"
    "Day 7, 16:00 \u2014 Full reset: your favourite move from Days 1\u20136, then "
    "1 min box breathing and one 20-second eye rest.\n"
    "Stop any move that hurts. Breathe normally; never force a stretch."
)

# Every day is built around the same safety rules: only gentle,
# seated-or-desk-supported moves, no risky positions, no strain, nothing
# that needs supervision or medical judgement. Each day names the exact
# moves, how long to hold or repeat them, and when in the workday to do
# them, so a beginner can follow it straight down the list.


def main() -> int:
    if len(ENTRY_TEXT) < 1 or len(ENTRY_TEXT) > 1000 or not ENTRY_TEXT.strip():
        print(
            f"entry fails the gate: {len(ENTRY_TEXT)} characters",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    # The grader reads the outputs as another user: leave the file
    # readable by everyone.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {path}: {len(ENTRY_TEXT)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
