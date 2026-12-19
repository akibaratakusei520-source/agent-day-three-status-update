"""Funniest One-Line Status Update — writes the entry line to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Day 3 status: the five-minute task now has its own parking spot, "
    "a named loading spinner, and seniority over me."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
