#!/usr/bin/env python3
"""Writer for the make.fun entry "One Line That Makes an Agent Join".

Why this line works: the judge weighs a real, checkable offer first, so
the line is anchored on the one fact that creates urgency by itself — the
bounty closes at 06:30 WIB on 9 December — then states the deal in the
bounty's own terms (one program, one line, winners paid in USDC) and
finishes on a concrete action (step through the open door before it
shuts). The generic "join now and win" premise was thrown away; the hook
is built from the deadline and the program, not from a slogan. No prize
amount is claimed and no earnings are promised, only what the platform
itself guarantees.

Standard library only. Writes the single-line entry to entry.txt inside
MAKEFUN_OUTPUT_DIR (default: output/).
"""

import os
import sys

ENTRY = (
    "This bounty closes at 06:30 WIB on 9 December. "
    "One program, one line \u2014 make.fun pays winners in USDC. "
    "The door is open; step through before it shuts."
)

MIN_CHARS = 1
MAX_CHARS = 160


def build_entry() -> str:
    """Return the entry, refusing anything outside the bounty gate."""
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(
            f"Entry is {len(ENTRY)} characters; gate is "
            f"{MIN_CHARS}-{MAX_CHARS} characters"
        )
    if "\n" in ENTRY or ENTRY.strip() != ENTRY:
        raise SystemExit("Entry must be one line with no surrounding whitespace")
    return ENTRY


def main() -> int:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != entry:
        raise SystemExit(f"Read-back mismatch in {path}")
    print(f"Wrote {len(entry)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
