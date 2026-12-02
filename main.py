"""Sell ice to a penguin, in one line — V3.

The pitch is a divorce settlement, not a weather report. She kept
the iceberg; the penguin kept the cube. The cube's selling point is
that it never brings up 2019 — and tonight it goes in his drink.
One concrete scene, one surprising mechanism: the ice that does not
argue back.
"""

import os
import sys
from pathlib import Path

PITCH = (
    "She kept the iceberg. This cube is yours, and unlike her, "
    "it never brings up 2019. Tonight, it goes in your drink."
)


def validate(text):
    """Enforce the sealed gate: 1-199 chars, one line, real text."""
    if not text or text != text.strip():
        raise SystemExit("pitch must be non-empty with no edge whitespace")
    if len(text) > 199:
        raise SystemExit(f"pitch is {len(text)} chars, over the 199 limit")
    if "\n" in text or "\r" in text:
        raise SystemExit("pitch must be a single line")
    return text


def write_entry(text):
    """Write entry.txt directly, world-readable, no temp files."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    path.chmod(0o644)
    return path


def main():
    text = validate(PITCH)
    write_entry(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
