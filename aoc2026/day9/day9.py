#!/usr/bin/python3
# Advent of code 2026 day 9
# See https://adventofcode.com/2026/day/9

from typing import Any

import aoc2026.modules as aoc

aoc.download_input("2026", "9")

from aoc2026.modules import grid as g
from aoc2026.modules.directions import UDLR_DIRECTIONS as UDLR

SYMBOLS = {
    '#': (set(), 0),
    '.': ({"U", "D", "L", "R"}, 0),
    '|': ({"U", "D"}, 2),
    "-": ({"L", "R"}, 3),
    "F": ({"R", "D"}, 5),
    "7": ({"L", "D"}, 7),
    "L": ({"R", "U"}, 11),
    "J": ({"L", "U"}, 13),
}


def solve(grid):
    dirty = True
    while dirty:
        dirty = False
        for dot in grid.find_cells('.'):
            connectables, known_connectables = get_connectables(grid, dot)
            if len(connectables) < 2:
                return None
            if len(connectables) == 2:
                insert = [s for s, ds in SYMBOLS.items() if connectables == ds[0]][0]
                grid[dot] = insert
                dirty = True
            elif len(known_connectables) == 2:
                insert = [s for s, ds in SYMBOLS.items() if known_connectables == ds[0]][0]
                grid[dot] = insert
                dirty = True
    return grid


def get_connectables(grid, dot) -> tuple[set[Any], set[Any]]:
    connectable = set()
    known_connectables = set()
    for d in UDLR.values():
        neighbour = grid.get(d.move(dot))
        if neighbour and d.reverse_name in SYMBOLS[neighbour][0]:
            connectable.add(d.name)
            if neighbour != '.':
                known_connectables.add(d.name)
    return connectable, known_connectables


def print_time(grid):
    total = 0
    for c, s in grid.items():
        time = (1 + 1000 * c[0] + c[1]) * SYMBOLS[s][1]
        total += time
    return total


grid = g.load_grid("input.txt")
part1 = solve(grid)
print(print_time(part1))


def is_closed_loop(grid, start_pos):
    pos = start_pos
    visited = set()
    while pos not in visited:
        visited.add(pos)
        c = grid[pos]
        if c == '.' or c == '#':
            return None
        _, connections = get_connectables(grid, pos)
        neighbours = [n for d in connections if (n := UDLR[d].move(pos))]
        if len(visited) > 2 and start_pos in neighbours:
            break
        next_pos = [n for n in neighbours if n not in visited]
        if not next_pos:
            return None
        pos = next_pos[0]

    return visited


def mini_solve(grid, previous_dot):

    loop = is_closed_loop(grid, previous_dot)
    if loop:
        if len(loop) == len(path_cells):
            return grid
        else:
            return None

    neighbour_dots = [n for d in UDLR.values() if (n := d.move(previous_dot)) and grid.get(n) == '.']
    for dot in neighbour_dots:
        connectables, known_connectables = get_connectables(grid, dot)
        if len(connectables) < 2:
            return None
        if len(connectables) == 2:
            insert = [s for s, ds in SYMBOLS.items() if connectables == ds[0]][0]
            grid[dot] = insert
            grid = mini_solve(grid, dot)
        elif len(known_connectables) == 2:
            insert = [s for s, ds in SYMBOLS.items() if known_connectables == ds[0]][0]
            grid[dot] = insert
            grid = mini_solve(grid, dot)

        if grid is None:
            return None

    return grid

def speculate(grid: g.Grid, path_cells, depth, previous_dot):

    dot = None
    if previous_dot:
        neighbour_dots = [n for d in UDLR.values() if (n := d.move(previous_dot)) and grid.get(n) == '.']
        if neighbour_dots:
            dot = neighbour_dots[0]
    if not dot:
        dot = grid.find_cell('.')
    if not dot:
        return grid

    connectables, known_connectables = get_connectables(grid, dot)

    possibles = [s for s, ds in SYMBOLS.items() if
                 s != '.' and s != '#' and connectables.issuperset(ds[0]) and known_connectables.issubset(ds[0])]

    for possible in possibles:
        speculate_grid = grid.clone()
        speculate_grid[dot] = possible
        if mini_solve(speculate_grid, dot) is None:
            continue

        solved_grid = speculate(speculate_grid, path_cells, depth+1, dot)
        if solved_grid:
            return solved_grid

    return None


path_cells = [p for p, c in part1.items() if c != '#']
part2 = speculate(part1, path_cells, 0, None)
print(print_time(part2))
