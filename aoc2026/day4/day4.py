#!/usr/bin/python3
# Advent of code 2026 day 4
# See https://adventofcode.com/2026/day/4

import aoc2026.modules as aoc
aoc.download_input("2026", "4")

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

def has_repeating_length(barcode, length):
    seq = ['?'] * length
    for i, c in enumerate(barcode):
        seq_pos = i % length
        if seq[seq_pos] == '?':
            seq[seq_pos] = c
        elif c != '?' and seq[seq_pos] != c:
            return False
    return True

def find_min_repeating_length(barcode):
    return next((i for i in range(1, len(barcode)) if has_repeating_length(barcode, i)), len(barcode))

print(sum(find_min_repeating_length(line) for line in lines))
print(find_min_repeating_length("".join(lines)))
