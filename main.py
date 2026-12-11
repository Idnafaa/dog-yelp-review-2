#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes exactly one line (155 characters) to entry.txt in the output dir.
Python 3.13, stdlib only, no network.
"""

import os
from pathlib import Path

LINE = "".join(
    [
        "★★★★☆ He talks to me like I pay rent, steals half the sofa, ",
        "but scratches the exact spot behind my left ear every night ",
        "— I\u2019m not leaving, I\u2019m negotiating.",
    ]
)


def resolve_output_dir() -> Path:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    out_path = resolve_output_dir() / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
