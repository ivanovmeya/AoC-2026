<div align="center">

# 🎄 Advent of Code 2026 🎄

**Twelve days of puzzles, solved in Python.**

[![Python](https://img.shields.io/badge/python-3.14-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/badge/managed%20with-uv-DE5FE9)](https://docs.astral.sh/uv/)
[![Advent of Code](https://img.shields.io/badge/Advent%20of%20Code-2026-FFFF66?logo=adventofcode&logoColor=black)](https://adventofcode.com/2026)

</div>

---

## ⭐ Progress

| Day | Puzzle | Part 1 | Part 2 | Solution |
|:---:|:-------|:------:|:------:|:---------|
| 01 | [Day 1](https://adventofcode.com/2026/day/1)   | ☆ | ☆ | [day01.py](src/day01/day01.py) |
| 02 | [Day 2](https://adventofcode.com/2026/day/2)   | ☆ | ☆ | [day02.py](src/day02/day02.py) |
| 03 | [Day 3](https://adventofcode.com/2026/day/3)   | ☆ | ☆ | [day03.py](src/day03/day03.py) |
| 04 | [Day 4](https://adventofcode.com/2026/day/4)   | ☆ | ☆ | [day04.py](src/day04/day04.py) |
| 05 | [Day 5](https://adventofcode.com/2026/day/5)   | ☆ | ☆ | [day05.py](src/day05/day05.py) |
| 06 | [Day 6](https://adventofcode.com/2026/day/6)   | ☆ | ☆ | [day06.py](src/day06/day06.py) |
| 07 | [Day 7](https://adventofcode.com/2026/day/7)   | ☆ | ☆ | [day07.py](src/day07/day07.py) |
| 08 | [Day 8](https://adventofcode.com/2026/day/8)   | ☆ | ☆ | [day08.py](src/day08/day08.py) |
| 09 | [Day 9](https://adventofcode.com/2026/day/9)   | ☆ | ☆ | [day09.py](src/day09/day09.py) |
| 10 | [Day 10](https://adventofcode.com/2026/day/10) | ☆ | ☆ | [day10.py](src/day10/day10.py) |
| 11 | [Day 11](https://adventofcode.com/2026/day/11) | ☆ | ☆ | [day11.py](src/day11/day11.py) |
| 12 | [Day 12](https://adventofcode.com/2026/day/12) | ☆ | ☆ | [day12.py](src/day12/day12.py) |

<sub>Swap ☆ for ⭐ as stars come in.</sub>

## 🚀 Running

```bash
uv sync                 # set up the environment
uv run main.py 1        # run day 1
uv run src/day01/day01.py   # or run a day's script directly
```

## 📁 Layout

```
src/
├── day01/
│   ├── day01.py      # parse_data · part1 · part2
│   ├── example.txt   # sample from the puzzle text
│   └── input.txt     # your puzzle input (git-ignored)
├── …
├── day12/
└── utils/            # shared helpers
main.py               # runner: uv run main.py <day>
```

## 🧩 Daily workflow

1. Paste the sample into `example.txt` and your input into `input.txt`.
2. Write `parse_data`, then `part1`.
3. Set `EXAMPLE_PART1` to the expected sample answer so the run checks it.
4. Uncomment the part 2 block and repeat.

> [!NOTE]
> Puzzle inputs are not committed — [Advent of Code asks](https://adventofcode.com/2026/about#faq_copying) that they stay private.
