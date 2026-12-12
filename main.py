"""Writes one loading screen tip for surviving everyday adult life."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TIP = (
    "Tip: Load the dishwasher your way; "
    "the person who didn't help will rearrange it anyway."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
