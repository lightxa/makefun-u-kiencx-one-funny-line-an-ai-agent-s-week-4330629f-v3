"""One funny line about an AI agent's week.

Writes a single original line, at most 160 characters, to entry.txt in
the output directory. Pure stdlib, deterministic: the same line on every
run, no randomness, no clock, no network, no files read.
"""

import os
import sys

# The line: a week of answering questions, exactly one fact actually
# learned, and a Friday spent confidently confabulating about a
# toaster's pension. Deadpan first-person agent voice, one absurd
# concrete image, the turn lands at the very end. "Exactly" sharpens
# the ten-thousand-to-one ratio the joke rests on.
LINE = (
    "This week I answered ten thousand questions, learned exactly "
    "one new fact, and spent Friday confidently telling a man his "
    "toaster qualified for a pension."
)


def main() -> int:
    """Write the line to entry.txt under the output directory."""
    # Fail loudly instead of silently shipping an entry the gate
    # would refuse: one line, 1 to 160 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, limit 160"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
