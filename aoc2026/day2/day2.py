#!/usr/bin/python3
# Advent of code 2026 day 2
# See https://adventofcode.com/2026/day/2
import functools
from collections import Counter

import aoc2026.modules as aoc
aoc.download_input("2026", "2")

with open("input.txt") as f:
    instructions = f.readline().strip()

SEQ = {c:i for i, c in enumerate("roygbv")}

def move(p, c):
    m = SEQ[c] - (p % len(SEQ))
    return m if m > 0 else m + len(SEQ)

def part1():
    return functools.reduce(lambda p, c: p + move(p, c), instructions, 0)

def best_move(p, remaining):
    return max(remaining.keys(), key=lambda c: move(p, c)) if remaining else None

def part2():
    p = 0
    remaining = Counter(instructions)
    while remaining:
        c = best_move(p, remaining)
        p += move(p, c)
        remaining = remaining - Counter({c: 1})
    return p

print(f"Part1: {part1()}")
print(f"Part2: {part2()}")
