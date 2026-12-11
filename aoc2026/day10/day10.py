#!/usr/bin/python3
# Advent of code 2026 day 10
# See https://adventofcode.com/2026/day/10

import re

import networkx as nx

from aoc2026.modules import grid as g
from aoc2026.modules import directions

import sys
import aoc2026.modules as aoc
aoc.download_input("2026", "10")

sys.setrecursionlimit(100000000)

with open("input.txt") as f:
    grids = [g.parse_grid(block) for block in f.read().split("\n\n")]

def add_to_graph(grid, graph, robots):
    for i, robot in enumerate(robots):
        # Move the first robot not in safe space
        if grid[robot] != 'S':
            can_move_to = [neighbour for direction in directions.UDLR_DIRECTIONS.values() if grid.get((neighbour := direction.move(robot))) != '#' and neighbour not in robots]
            for move_to in can_move_to:
                next_robots = list(robots)
                next_robots[i] = move_to
                next_robots = tuple(next_robots)
                if not graph.get_edge_data(robots, next_robots):
                    graph.add_edge(robots, next_robots, distance=1)
                    add_to_graph(grid, graph, next_robots)
            break

def add_to_graph_broadcast_mode(grid, graph, robots):
    for direction in directions.UDLR_DIRECTIONS.values():
        next_robots = list(robots)
        for i, robot in enumerate(robots):
            move_to = direction.move(robot)
            if grid.get(move_to) == '#' or move_to in next_robots:
                # Cannot move
                move_to = robot
            next_robots[i] = move_to

        next_robots = tuple(next_robots)
        if robots != next_robots and not graph.get_edge_data(robots, next_robots):
            graph.add_edge(robots, next_robots, distance=1)
            add_to_graph_broadcast_mode(grid, graph, next_robots)

def solve(grid: g.Grid, broadcast_mode):
    grid.print()
    initial_robots = tuple(grid.find_cells("@"))
    target_robots = tuple(grid.find_cells("S"))
    graph = nx.DiGraph()
    if not broadcast_mode:
        add_to_graph(grid, graph, initial_robots)
    else:
        add_to_graph_broadcast_mode(grid, graph, initial_robots)
    print(graph)
    return nx.shortest_path(graph, initial_robots, target_robots)



total = 1
for grid in grids:
    shortest_path = solve(grid, True)
    for p in shortest_path:
        print(p)
    total *= len(shortest_path) - 1
print(total)

