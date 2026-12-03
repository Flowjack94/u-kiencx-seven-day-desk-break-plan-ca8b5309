#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan: writes the plan to entry.txt.

Output dir honours MAKEFUN_OUTPUT_DIR (fallback /output)."""

import os

PLAN = (
    "7-DAY DESK-BREAK PLAN \u2014 5 minutes a day, no equipment, at your desk.\n"
    "Mon 10:00 \u2014 Neck & shoulders: slow neck rolls 30s each way, "
    "shoulder rolls 10x, chin tucks 10x for 5s.\n"
    "Tue 11:00 \u2014 Eye rest: 20-20-20 rule \u2014 every 20 minutes look "
    "20 feet away for 20 seconds; palm your eyes 30s, slow blinks 10x.\n"
    "Wed 14:00 \u2014 Posture reset: sit tall, feet flat; roll shoulders "
    "back 10x, press palms into desk 10s x3, stand and reach up 20s.\n"
    "Thu 15:00 \u2014 Breathing reset: box breathing 60s \u2014 breathe in 4s, "
    "hold 4s, out 4s, hold 4s, repeat 4x; drop shoulders on each exhale.\n"
    "Fri 10:30 \u2014 Wrists & back: wrist circles 20s each way, finger "
    "spreads 10x, seated twist 20s each side, chair cat-cow 30s.\n"
    "Sat 11:00 \u2014 Legs & circulation: seated march 30s, ankle circles "
    "20s each foot, calf raises 15x, slow stand-and-sit 10x.\n"
    "Sun \u2014 Full reset: 20-20-20 eyes, chin tucks 10x, shoulder rolls "
    "10x, box breathing 60s. Move gently; stop if anything hurts."
)


def main():
    # PLAN is 923 chars: inside the 1-1000 char gate, 7 days, one
    # routine each of 5 minutes or less, no equipment.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
