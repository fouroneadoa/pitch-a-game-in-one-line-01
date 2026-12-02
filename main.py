"""LIGHTKEEPER — Pitch a Game in One Line.

The pitch, exactly as submitted (134 characters, under the 140 cap):

    LIGHTKEEPER: Every ship your lamp saves costs you one year of life —
    guide 12 ships home before it dies, or die in the dark with them.

The stakes: the lamp is the keeper's life. Every ship it saves burns one
year of the keeper's life, and the lamp itself is dying too — the keeper
must guide 12 ships home before it dies, or die in the dark with them.
One sentence, one trade, one deadline.

This script writes that single line, with no trailing newline, to
``entry.txt`` inside the output directory the grader provides
(``MAKEFUN_OUTPUT_DIR``, falling back to ``OUT_DIR``).
"""

import hashlib
import os
import sys

# The pitch line, verbatim, built from its three named beats.
# Do not edit a single character of any part.
TITLE = "LIGHTKEEPER: "
HOOK = "Every ship your lamp saves costs you one year of life — "
STAKES = "guide 12 ships home before it dies, or die in the dark with them."
LINE = TITLE + HOOK + STAKES

# The bounty caps a one-line pitch at 140 characters.
MIN_CHARS = 1
MAX_CHARS = 140

# sha256 of the line encoded as UTF-8, with no trailing newline
# (134 characters, 136 bytes: the em dash is 3 bytes).
EXPECTED_SHA256 = (
    "b89bba3a326d35416c96096d9f548f6135869f1f81458082b70a971c9336b594"
)


def check_line_gate(text: str) -> None:
    """Enforce the bounty gate: a one-line pitch of 1 to 140 characters."""
    if not text.strip():
        raise SystemExit("line gate failed: pitch is empty or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"line gate failed: {len(text)} chars, must be "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )


def output_dir() -> str:
    """Return the grader's output directory, preferring MAKEFUN_OUTPUT_DIR."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    raise SystemExit("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")


def main() -> int:
    check_line_gate(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            f"internal error: sha256 mismatch ({digest} != {EXPECTED_SHA256})"
        )
    with open(path, "wb") as handle:
        handle.write(data)
    print(f"wrote {path} ({len(LINE)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
