"""One-line advice for someone starting over.

Writes the chosen line to entry.txt in the output directory.
"""

import os
from pathlib import Path

LINE = (
    "Throw away one thing you kept out of guilt before noon, "
    "then set one thing you love on the empty shelf."
)


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if raw:
        return Path(raw)
    return Path("/output")


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise SystemExit(
            f"entry line is {len(LINE)} characters; must be 1-120"
        )
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("entry line must be exactly one sentence")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
