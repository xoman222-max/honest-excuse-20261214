"""Write one honest excuse for a missed deadline to the output directory."""

import os
from pathlib import Path

LINE = (
    "Sorry, I took your 'no rush' literally for three days; "
    "Thursday's URGENT invite taught me it meant 'rush, but in a calm voice'."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("excuse must be 1-280 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
