"""Advent of Code 2026 — Day 2.
https://adventofcode.com/2026/day/2
"""

import pathlib
from collections import Counter

DAY_DIR = pathlib.Path(__file__).parent

PART_1_EXPECTED = [16, 11, 30, 35]

PART_2_EXPECTED = [32, 33, 55, 103]

def part1(program):
    print(f"Part 1: program = {program}")
    waypoint = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    d = 0
    current = 'r'
    # current - current letter
    # next - next latter (instruction from program - inst)
    # current_pos - is int position of current  inside waypoint
    # next_pos - is int position we are calculating distance to inside waypoint
    # after one cycle current letter should become next latter

    for inst in program:
        next_pos = waypoint[inst]
        current_pos = waypoint[current]
        d += distance(current_pos, next_pos, len(waypoint))
        current = inst

    return d

def distance(current_pos: int, next_pos: int, length) -> int:
    d = 0
    if next_pos == current_pos:
        d = length
    elif next_pos > current_pos:
        d = next_pos - current_pos
    else:
        d = length - current_pos + next_pos
    return d


def part2(program):
    waypoint = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    d = 0
    current = 'r'
    counters = Counter(program)

    #high level algo
    # take furthest from current that is still has not been used
    # calc distance: counters[furthest] * d
    # make the furthest new current

    # finish when there are no unused left.

    def furthest(source) -> str:
        res = source
        maxi = 0
        d = 0
        for dist in counters.keys():
            d = distance(waypoint[source], waypoint[dist], len(waypoint))
            if d >= maxi:
                maxi = d
                res = dist

        return res

    while counters:
        f = furthest(current)
        fd = distance(waypoint[current], waypoint[f], len(waypoint))

        if f == current:
            d += counters[f] * fd
            counters.pop(current, None)
        else:
            d += fd
            counters[f] -= 1
            if counters[f] == 0:
                counters.pop(current, None)

        current = f

    return d


def run(name: str, solver, data, expected=None) -> None:
    result = solver(data)
    print(f"Actual: {name}: {result}")
    if expected is not None:
        assert result == expected, f"{name} is wrong: got {result}, expected {expected}"


if __name__ == "__main__":
    examples = (DAY_DIR / "example.txt").read_text().rstrip().splitlines()
    puzzle = (DAY_DIR / "input.txt").read_text().rstrip()

    zipped = list(zip(examples, PART_1_EXPECTED))

    if examples:
        for program, answer in zipped:
            print(f"Program: {program} expected = {answer}")
            run("example part1", part1, program, answer)

    if puzzle:
        run("input part1", part1, puzzle)


    examples = ["rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]
    if examples:
        zipped = list(zip(examples, PART_2_EXPECTED))
        for program, answer in zipped:
            run("example part2", part2, program, answer)

    if puzzle:
        run("input   part2", part2, puzzle)
