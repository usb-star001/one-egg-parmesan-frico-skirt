"""One Egg, One Seriously Upgraded Breakfast — make.fun entry program.

Writes the single gated entry line to /output/entry.txt.
The upgrade is one addition only: 20g grated Parmesan fried into a
crisp frico skirt under one egg, quantified by grams and minutes.
"""
import os
from pathlib import Path

ENTRY = (
    "Fry one egg on 20g grated Parmesan for 2 minutes until the cheese "
    "becomes a crisp, salty frico skirt; keep the white silky and break "
    "the molten, jammy yolk over the crunch."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
