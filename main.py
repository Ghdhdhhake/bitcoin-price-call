#!/usr/bin/env python3
"""Entry for make.fun's "Bitcoin Price Call: One Number, One Case".

The contest asks for a 280-character forecast: a specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026, plus the reasoning. Bitcoin traded near $51,800 on 4 December 2026 after a sharp sell-off; this entry calls a relief bounce.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (at most 280 characters,
one line) before anything is written, so a bad edit fails loudly here
instead of at judging time.
"""

import os

ENTRY = '$53,200 by 21:00 WIB, 5 December. The 4 December crash to $50,730 flushed $1.4B of longs; the low held, funding reset, and dip buyers are already lifting spot. A relief bounce to the $53k shelf is the easy trade; a break of $50,700 voids it.'


def main() -> None:
    # Gate: the contest counts characters and lines exactly.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 0 < len(ENTRY) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
