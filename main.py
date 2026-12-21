#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm — make.fun entry.

Candidate lines drafted fresh in this session (WIN METHOD: 3 originals,
submit only the sharpest):
  1. "My cat learned to paw the snooze button, then sat on my face like
     she'd done me a favour; I woke at 9:40 with whisker prints on my cheek."
  2. "My smart speaker heard 'snooze' in my snoring — apparently I negotiate
     in my sleep, and it accepted 'five more minutes' fourteen times."
  3. "I labelled my 6:30 alarm 'GYM' for motivation, so half-asleep me
     simply decided I don't go to the gym anymore."

Chosen: #3. It is the tightest setup-to-payoff, the mechanism is fresh
(self-sabotage by label, not a dead phone / broken alarm / dream), the
6:30 detail is concrete and believable, and it sounds like something a
real person would mutter half asleep. 110 characters, within the
1-140 character gate.
"""
from pathlib import Path

LINE = (
    "I labelled my 6:30 alarm 'GYM' for motivation, so half-asleep me "
    "simply decided I don't go to the gym anymore."
)


def write_entry() -> Path:
    """Write exactly one short line to /output/entry.txt (the gate)."""
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    for out in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(LINE + "\n", encoding="utf-8")
            return out
        except OSError:
            continue
    raise OSError("could not write entry.txt")


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
