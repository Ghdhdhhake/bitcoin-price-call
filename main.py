#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — make.fun entry.

The contest asks for a 280-character forecast: a specific BTC/USD
price for 21:00 WIB (14:00 UTC) on 5 December 2026, plus the
reasoning. Bitcoin traded near $51,800 on 4 December 2026 after a
sharp sell-off; this entry calls a relief bounce. The entry is at
most 280 characters on one line; the assert below enforces that
before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 241 characters — BTC $53,200 by 21:00 WIB, 5 December.
ENTRY = "$53,200 by 21:00 WIB, 5 December. The 4 December crash to $50,730 flushed $1.4B of longs; the low held, funding reset, and dip buyers are already lifting spot. A relief bounce to the $53k shelf is the easy trade; a break of $50,700 voids it."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
