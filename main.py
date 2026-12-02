#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes one pitch line (134 chars, under the 140-char cap) to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to $OUT_DIR).

The line: LIGHTKEEPER — every ship your lamp saves costs you one year
of life; guide 12 ships home before the light dies, or die in the
dark with them.

Why this line (L-TW2-06: 2 concrete anchors + 3 beats + punch in the
final clause; L1-L5):
- 2 concrete anchors: the lamp, 12 ships (plus "one year of life").
- 3 beats: save ships -> each rescue costs a year of your life ->
  race the dying light.
- Final clause reframes the whole line: the rescuer shares the doom
  ("or die in the dark with them") — the hero is also doomed.
- Original: a lighthouse keeper whose rescues are paid for in years
  of his own life; a moral-arithmetic countdown, not a genre reskin.
- Clear on first read: name the game (LIGHTKEEPER), the hook (rescues
  cost years), the play (guide 12 ships home before the light dies).
- Concrete moment of play: guiding ships home while your own light
  dies — an editor can see the game at once.
"""

import os
import sys

LINE = (
    "LIGHTKEEPER: Every ship your lamp saves costs you one year of life "
    "\u2014 guide 12 ships home before it dies, or die in the dark with them."
)

MAX_CHARS = 140


def validate(text):
    """The gate: 1 to 140 UTF-8 chars, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR (or OUT_DIR) is not set", file=sys.stderr)
        return 1
    if not validate(LINE):
        print("line fails the 1-140 char gate", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
