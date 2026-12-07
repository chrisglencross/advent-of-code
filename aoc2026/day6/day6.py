#!/usr/bin/python3
# Advent of code 2026 day 6
# See https://adventofcode.com/2026/day/6
import math
from aoc2026.modules import grid as g

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

graph = {}
for line in lines:
    n0, rest = line.split("-")
    ns = rest.split(",")
    for n in ns:
        graph.setdefault(n0, set()).add(n)
        graph.setdefault(n, set()).add(n0)

nodes = graph.keys()
corners = sorted([n for n in nodes if len(graph[n]) == 2])
size = int(math.sqrt(len(nodes)))

def get_grid():
    coords = {}
    placed = set()

    def get_unplaced_neighbours(node, placed):
        return sorted(graph[node] - placed)

    for y in range(0, size):
        for x in range(0, size):

            if x == 0 and y == 0:
                node = corners[0]

            elif x == 0:
                candidates = get_unplaced_neighbours(coords[(x, y - 1)], placed)
                node = candidates[0]

            else:
                candidates = get_unplaced_neighbours(coords[(x - 1, y)], placed)
                right_candidates = [n for n in candidates if len(get_unplaced_neighbours(n, placed)) <= 2]
                if y > 0:
                    right_candidates = [n for n in right_candidates if coords[(x, y - 1)] in graph[n]]
                node = right_candidates[0]

            coords[(x, y)] = node
            placed.add(node)

    return g.Grid(coords)


def shift_and_rotate(grid):
    for rotated in [
        grid,
        grid.rotate_cw(),
        grid.rotate_cw().rotate_cw(),
        grid.rotate_cw().rotate_cw().rotate_cw(),
        grid.flip_x(),
        grid.flip_x().rotate_cw(),
        grid.flip_x().rotate_cw().rotate_cw(),
        grid.flip_x().rotate_cw().rotate_cw().rotate_cw(),
    ]:
        x1, y1 = rotated.find_cell("1")
        x2, y2 = rotated.find_cell("2")
        x3, y3 = rotated.find_cell("3")
        if x2 - x1 == 29 - 47 and y2 - y1 == 59 - 30 and x3 - x1 == 56 - 47 and y3 - y1 == 35 - 30:
            return rotated.translate(47 - x1, 30 - y1)
    raise "Unable to transform grid to coordinates"

grid = get_grid()
print(f"Part 1: {grid[(size // 2, size // 2)]}")
print(f"Part 2: {','.join(str(c) for c in shift_and_rotate(grid).find_cell('2026'))}")
