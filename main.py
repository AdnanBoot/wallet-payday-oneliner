"""Wallet Payday one-liner entry.

Writes the entry line to entry.txt under MAKEFUN_OUTPUT_DIR (or /output).
"""

import os
from pathlib import Path

# The line, assembled from fresh segments (output is one 136-char line).
LINE = (
    "Yesterday I held a whole paycheck; today I'm a leather "
    "hammock for three coins, an expired coupon, and a receipt "
    "I'm too scared to read."
)


def write_entry() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    # Entry point: emit the one line and exit.
    write_entry()


if __name__ == "__main__":
    main()
