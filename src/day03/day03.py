"""Advent of Code 2026 — Day 3.

https://adventofcode.com/2026/day/3
"""

import pathlib

DAY_DIR = pathlib.Path(__file__).parent

PART1_EXPECTED = [1, 1, 1, 1, 2, 2, 2, 2, 5, 30]

PART2_EXPECTED = [1, 1, 1, 1, 6, 6, 5, 196]

def parse_data(puzzle_input: str):
    return puzzle_input.splitlines()

def part1(grid: list[str]):
    print(f"Solving\n{"\n".join(grid)}")
    rows = len(grid)
    cols = len(grid[0])
    print(f"Map {rows} x {cols}")

    squares = count_straight_squares(grid)

    return squares


def count_straight_squares(grid: list[str]) -> int:
    squares = 0
    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#':
                for side_length in range(1, min(rows - r, cols - c)):
                    right = (r, c + side_length)
                    bottom = (r + side_length, c)
                    bottom_right = (r + side_length, c + side_length)

                    checks = [right, bottom, bottom_right]
                    if all(grid[rs][rc] == '#' for (rs, rc) in checks):
                        squares += 1
    return squares


def part2(grid):
    rows = len(grid)
    cols = len(grid[0])

    squares = 0

    print(f"\nSolving\n{"\n".join(grid)}")

    # we need to save squares that are counted already.
    counted = set()

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#':
                for r2 in range(r, rows):
                    for c2 in range(c, cols):
                        if r2 == r and c2 == c:
                            continue

                        if grid[r2][c2] != '#':
                            continue

                        r3 = r2 + (c2 - c)
                        c3 = c2 - (r2 - r)

                        r4 = r3 - (c2 - c3)
                        c4 = c3 - (r3 - r2)

                        if r2 >= rows or c2 >= cols or r3 >= rows or c3 >= cols or r4 < 0 or c4 < 0:
                            continue

                        if grid[r3][c3] != '#':
                            continue

                        if grid[r4][c4] == '#':
                            square = [(r, c), (r2, c2), (r3, c3), (r4, c4)]
                            key = frozenset(square)
                            if key not in counted:
                                counted.add(key)
                                squares += 1

    return squares


def run(name: str, solver, data, expected=None) -> None:
    result = solver(data)
    print(f"{name}: {result} ==? {expected}")
    if expected is not None:
        assert result == expected, f"{name} is wrong: got {result}, expected {expected}"


if __name__ == "__main__":
    examples_raw = (DAY_DIR / "example.txt").read_text().rstrip()
    examples = [block.split() for block in examples_raw.strip().split("\n\n") if block.strip()]

    puzzle = (DAY_DIR / "input.txt").read_text().rstrip()

    for example, expected in list(zip(examples, PART1_EXPECTED)):
        run("example part1", part1, example, expected)

    if puzzle:
        run("input   part1", part1, parse_data(puzzle), 314)

    examples_raw2 = (DAY_DIR / "example2.txt").read_text().rstrip()
    examples2 = [block.split() for block in examples_raw2.strip().split("\n\n") if block.strip()]

    for example, expected in list(zip(examples2, PART2_EXPECTED)):
        run("example part2", part2, example, expected)

    if puzzle:
        run("input   part2", part2, parse_data(puzzle), 1596)
