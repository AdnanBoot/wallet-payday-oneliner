import os
from pathlib import Path

LINE = (
    "I survived payday for six hours: rent took the big bills, a Steam sale "
    "took the rest, and now I'm guarding coins for instant noodles until Friday."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
