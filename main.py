#!/usr/bin/env python3
"""Write one dog Yelp review to /output/entry.txt.

Entry for the make.fun bounty "Your Dog's One-Line Yelp Review of Living With You"
($2, https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde), by @piratedyan-02.
Fixed deterministic line, 188/199 characters.
"""
import os
from pathlib import Path
LINE = "★★★★☆ Would live here again. Chef drops toast crusts, belly service is prompt, but management locks the bathroom door and calls my best slipper 'evidence.' Docking one star for the vacuum."
def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
