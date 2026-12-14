"""Write the one-line late excuse for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my GPS took a shortcut through my childhood, "
    "and I stopped to warn myself about this meeting."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
