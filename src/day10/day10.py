"""Advent of Code 2026 — Day 10.

https://adventofcode.com/2026/day/10
"""

import pathlib

DAY_DIR = pathlib.Path(__file__).parent

PART1_EXPECTED = None
PART2_EXPECTED = None


def parse_data(puzzle_input: str):
    return puzzle_input.splitlines()


def part1(data):
    pass


def part2(data):
    pass


def run(name: str, solver, data, expected=None) -> None:
    result = solver(data)
    print(f"{name}: {result}")
    if expected is not None:
        assert result == expected, f"{name} is wrong: got {result}, expected {expected}"


if __name__ == "__main__":
    example = (DAY_DIR / "example.txt").read_text().rstrip()
    puzzle = (DAY_DIR / "input.txt").read_text().rstrip()

    if example:
        run("example part1", part1, parse_data(example), PART1_EXPECTED)
    if puzzle:
        run("input   part1", part1, parse_data(puzzle))

    # if example:
    #     run("example part2", part2, parse_data(example), PART2_EXPECTED)
    # if puzzle:
    #     run("input   part2", part2, parse_data(puzzle))
