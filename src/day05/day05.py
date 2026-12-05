"""Advent of Code 2026 — Day 5.

https://adventofcode.com/2026/day/5
"""

import pathlib
import sys

DAY_DIR = pathlib.Path(__file__).parent

PART1_EXPECTED = 4268
PART2_EXPECTED = 35332647

# [9] [*9] [/2] [1->9] [oct] [bksp]
operations_example = [
    lambda x: x * 10 + 9,
    lambda x: x * 9,
    lambda x: x // 2,
    lambda x: int(str(x).replace('1', '9')),
    lambda x: int(oct(x)[2:]),
    lambda x: x // 10,
]

# [0->7] [/2] [1] [*8] [1->9] [oct] [*7] [bksp] [3]
operations_input = [
    lambda x: int(str(x).replace('0', '7')),
    lambda x: x // 2,
    lambda x: x * 10 + 1,  # append digit 1
    lambda x: x * 8,
    lambda x: int(str(x).replace('1', '9')),
    lambda x: int(oct(x)[2:]),
    lambda x: x * 7,
    lambda x: x // 10,
    lambda x: x * 10 + 3,
]

def part1(operations):
    screens = set()

    def solve(screen, presses):
        if presses == 3:
            screens.add(screen)
            return

        for button in operations:
            solve(button(screen), presses + 1)

    for i in range(3):
        solve(0, 0)

    return sum(screens)


def part2(operations):
    sys.setrecursionlimit(10_000)

    visited = set()

    def solve(screen):
        visited.add(screen)

        for op in operations:
            next = op(screen)
            if next not in visited and len(str(next)) <= 4:
                solve(next)

    solve(0)

    return sum(visited)


def run(name: str, solver, data, expected=None) -> None:
    result = solver(data)
    print(f"{name}: {result}")
    if expected is not None:
        assert result == expected, f"{name} is wrong: got {result}, expected {expected}"


if __name__ == "__main__":
    example = (DAY_DIR / "example.txt").read_text().rstrip()
    puzzle = (DAY_DIR / "input.txt").read_text().rstrip()

    if example:
        run("example part1", part1, operations_example, PART1_EXPECTED)
    if puzzle:
        run("input   part1", part1, operations_input)

    if example:
        run("example part2", part2, operations_example, PART2_EXPECTED)
    if puzzle:
        run("input   part2", part2, operations_input)
