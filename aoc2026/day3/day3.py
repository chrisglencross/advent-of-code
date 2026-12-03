##!/usr/bin/python3
# Advent of code 2026 day 3
# See https://adventofcode.com/2026/day/3

import aoc2026.modules.grid as g

import aoc2026.modules as aoc
aoc.download_input("2026", "3")

grid = g.load_grid("input.txt")

width = grid.get_width()
height = grid.get_height()
assert width == height

part1 = 0
for x, y in grid.find_cells("#"):
    for d in range(1, grid.get_width()):
        if grid.get((x+d, y)) == '#' and grid.get((x, y+d)) == '#' and grid.get((x+d, y+d)) == '#':
            part1 += 1
print(part1)

part2 = 0
for x, y in grid.find_cells("#"):
    # x, y are the left-most cell of the square (top-left most if no skew)
    for d in range(1, min(width-x, width-y)):
        for skew in range(0, width + 1):
            if grid.get((x + d, y - skew)) == '#' and grid.get((x + skew, y + d)) == '#' and grid.get((x + skew + d, y - skew + d)) == '#':
                part2 += 1
print(part2)