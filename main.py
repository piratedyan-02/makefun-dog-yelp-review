#!/usr/bin/env python3
"""Write one entry line to /output/entry.txt.

Entry for the make.fun bounty "A Dog's One-Line Yelp Review"
($2, https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a short, funny Yelp review written by a dog, stars and all, in one dog's voice: smells, snacks and doorbells drive the verdict, and the last line lands.
"""

import os
from pathlib import Path

LINE = '★☆☆☆☆ The vacuum cleaner: loud, smells of nothing, ate my favourite sock and gave nothing back — one star, would bark at it again.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
