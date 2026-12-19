#!/usr/bin/env python3
"""One confessional line: terrible advice, faithfully obeyed, bill attached."""

import sys
from pathlib import Path

# Sharper than the landlord draft: familiar advice, one irreversible
# public mistake, and a penalty that keeps following the speaker around.
LINE = (
    "'Wing the speech\u2014nobody listens.' I thanked the wrong bride "
    "by name; I'm now banned from microphones at family events."
)


def main(argv):
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    assert "\n" not in LINE, "entry must stay on one line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} characters"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
