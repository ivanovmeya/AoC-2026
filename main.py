"""Run one Advent of Code 2026 day: `uv run main.py 5`."""

import runpy
import sys
import pathlib

SRC = pathlib.Path(__file__).parent / "src"


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("usage: uv run main.py <day>")

    day = f"day{int(sys.argv[1]):02d}"
    script = SRC / day / f"{day}.py"
    if not script.exists():
        sys.exit(f"no such day: {script}")

    print(f"🎄 {day}")
    runpy.run_path(str(script), run_name="__main__")


if __name__ == "__main__":
    main()
