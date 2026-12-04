#!/usr/bin/env python3
"""Turn $25 into more money within 7 days, in one line.

The line is written exactly as given: 232 Unicode code points,
inside the competition gate of 1-240.
Python 3, standard library only, no network.
"""

import os

TEXT = "Buy five $5 thrift-store mugs, list each at $12 on Facebook Marketplace today; sell four by day 4 for $48, drop the last to $8 — $25 becomes $56 in a week; if nothing sells in 3 days, cut all to $9 and cross-post to two more groups."

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(TEXT) <= 240, len(TEXT)
    assert TEXT == TEXT.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
