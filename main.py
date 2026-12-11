#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes exactly one line (155 characters) to entry.txt in the output dir.
Python 3.13, stdlib only, no network.
"""

import os
from pathlib import Path

LINE = (
    "★★★★☆ He talks to me like I pay rent, steals half the sofa, "
    "but scratches the exact spot behind my left ear every night "
    "— I\u2019m not leaving, I\u2019m negotiating."
)


def resolve_output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    return Path("/output")


def write_entry(directory: Path) -> Path:
    target = directory / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


def main() -> None:
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
