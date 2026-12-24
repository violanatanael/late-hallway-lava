"""Hallway Lava, Laundry Rescue Boat — one line to /output/entry.txt."""
import os

LINE = "Sorry I'm late: at 8:03 my neighbor's toddler declared the hallway lava, and I legally had to wait for a rescue boat made of laundry."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
