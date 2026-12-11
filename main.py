#!/usr/bin/env python3
"""The Houseplant's Long Memory — one cutting line from a neglected houseplant.

Writes the note to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: the same line every run, byte for byte.
"""

import os
from pathlib import Path

# The note itself: polite on the surface ("Thank you"), cutting underneath
# (the sun keeps its appointments; the owner does not). One concrete detail
# of plant life — the lean toward the window — and the feeling is never named.
LINE = "Thank you \u2014 I've taken to leaning toward the window; the sun, at least, keeps its appointments."


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
