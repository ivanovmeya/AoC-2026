"""
Advent of Code 2026 — Day 1.
https://adventofcode.com/2026/day/1
"""
import heapq
import math
import pathlib
from collections import Counter

DAY_DIR = pathlib.Path(__file__).parent

EXAMPLE_PART1 = 186276
EXAMPLE_PART2 = 193050


def parse_data(puzzle_input: str):
    return puzzle_input.splitlines()


def part1(data) -> int:
    # find 3 most common ids
    # count table. then max heap


    #concise built in Counter and it's most_common method
    counts = Counter(int(line) for line in data)
    return math.prod(id for id, c in counts.most_common(3))

    # counts = dict()
    # for line in data:
    #     num = int(line)
    #     counts[num] = counts.get(num, 0) + 1
    #
    # min_heap = []
    # for key,value in counts.items():
    #     if len(min_heap) < 3:
    #         heapq.heappush(min_heap, (value, key))
    #     elif value > min_heap[0][0]:
    #         heapq.heapreplace(min_heap, (value, key))
    #
    # return math.prod(key for value, key in min_heap)


def part2(data):
    # concise built in Counter and it's most_common method
    # counts = Counter(int(line) for line in data)
    # return math.prod(id for id, c in counts.most_common()[-3:])

    # heapq methods
    counts = Counter(int(line) for line in data)
    return math.prod(heapq.nsmallest(3, counts, key = lambda x: counts[x]))

    #manual counter and heap
    # counts = dict()
    # for line in data:
    #     num = int(line)
    #     counts[num] = counts.get(num, 0) - 1
    #
    # min_heap = []
    # for key,value in counts.items():
    #     if len(min_heap) < 3:
    #         heapq.heappush(min_heap, (value, key))
    #     elif value > min_heap[0][0]:
    #         heapq.heapreplace(min_heap, (value, key))
    #
    # return math.prod(key for value, key in min_heap)


def run(name: str, solver, data, expected=None) -> None:
    result = solver(data)
    print(f"{name}: {result}")
    if expected is not None:
        assert result == expected, f"{name} is wrong: got {result}, expected {expected}"


if __name__ == "__main__":
    example = (DAY_DIR / "example.txt").read_text().rstrip()
    puzzle = (DAY_DIR / "input.txt").read_text().rstrip()

    if example:
        run("example part1", part1, parse_data(example), EXAMPLE_PART1)
    if puzzle:
        run("input   part1", part1, parse_data(puzzle))

    if example:
        run("example part2", part2, parse_data(example), EXAMPLE_PART2)
    if puzzle:
        run("input   part2", part2, parse_data(puzzle))
