#!/usr/bin/env python3
"""Write the houseplant's annual performance review of its owner."""

import os
from pathlib import Path

LINE = (
    "Needs Improvement: drowned on Tuesdays, abandoned for nine days, best "
    "leaves rotated to the wall. I now manage the windowsill; you are on a "
    "30-day watering plan, pending review."
)


def write_line(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        write_line(Path(configured) / "entry.txt")
        return
    try:
        write_line(Path("/output/entry.txt"))
    except OSError:
        write_line(Path("./output/entry.txt"))


if __name__ == "__main__":
    main()
