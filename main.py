#!/usr/bin/env python3
"""Write the sharpest one-line ETH call for 10 December 2026 to entry.txt.

The call commits to a single direction (down, below $1,400), names one
checkable catalyst (a hot US November CPI print landing on 10 December),
and pins one exact invalidation price ($1,467): if ETH trades above it,
the call is dead. The text is a fixed constant, so the grader's two runs
always produce the same bytes.
"""

import os

CALL = (
    "ETH falls below $1,400 on 10 December as a hot US November CPI print "
    "ends the oversold rebound from $1,243; the call is dead if ETH trades "
    "above $1,467."
)


def main() -> None:
    """Write the call to the harness output directory and report its size."""
    if not 1 <= len(CALL) <= 240:
        raise SystemExit(f"call is {len(CALL)} characters, outside the 1-240 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CALL)
    print(f"wrote {path}: {len(CALL)} characters")


if __name__ == "__main__":
    main()
