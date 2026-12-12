import os
from pathlib import Path

LINE = (
    "Yesterday I held a whole paycheck; today I'm a leather hammock for "
    "three coins, an expired coupon, and a receipt I'm too scared to read."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# finishing pass: verified line verbatim (136 chars), re-authored for bundle
# entry for u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22
