#!/usr/bin/python3
# Advent of code 2025 day 1
# See https://adventofcode.com/2025/day/1
import functools
import itertools
import operator

import aoc2026.modules as aoc
aoc.download_input("2026", "1")

with open("input.txt") as f:
    numbers = [int(line.strip()) for line in f.readlines()]

def get_three(reverse: bool) -> int:
    counts = [(n, len(list(ns))) for n, ns in itertools.groupby(sorted(numbers))]
    sorted_counts = sorted(counts, key=operator.itemgetter(1), reverse=reverse)
    return functools.reduce(operator.mul, (n[0] for n in sorted_counts[0:3]), 1)

print(f"Part 1: {get_three(True)}")
print(f"Part 2: {get_three(False)}")
