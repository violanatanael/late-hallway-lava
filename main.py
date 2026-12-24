"""Hallway Lava, Laundry Rescue Boat.

A one-line excuse for being late: at 8:03 the neighbor's toddler
declared the hallway lava, and the law of the game required waiting
for a rescue boat made entirely of laundry.

Running this module writes that single line to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "Sorry I'm late: at 8:03 my neighbor's toddler declared the hallway "
    "lava, and I legally had to wait for a rescue boat made of laundry."
)


def write_entry() -> Path:
    """Write the late-again line to entry.txt and return the file path."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    return entry_path


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(ENTRY_LINE)} characters)")
