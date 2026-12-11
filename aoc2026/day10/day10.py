#!/usr/bin/python3
# Advent of code 2026 day 10
# See https://adventofcode.com/2026/day/10
import itertools
from functools import lru_cache

from aoc2026.modules import grid as g
from aoc2026.modules import directions

import heapq
import aoc2026.modules as aoc
aoc.download_input("2026", "10")

with open("input.txt") as f:
    grids = [g.parse_grid(block) for block in f.read().split("\n\n")]

def get_distances_to_safe_place(grid: g.Grid):
    cells = grid.find_cells("S")
    distances = {cell: 0 for cell in cells}
    dirty = cells
    while dirty:
        cell = dirty.pop()
        distance = distances[cell]
        next_cells = [neighbour for direction in directions.UDLR_DIRECTIONS.values() if grid.get((neighbour := direction.move(cell))) != '#']
        for next_cell in next_cells:
            prev_distance = distances.get(next_cell)
            if prev_distance is None or prev_distance > distance + 1:
                distances[next_cell] = distance + 1
                dirty.append(next_cell)
    return distances

def get_next_states(grid, robots):
    result = []
    for i, robot in enumerate(robots):
        # Move the first robot not in safe space
        if grid[robot] != 'S':
            can_move_to = [neighbour for direction in directions.UDLR_DIRECTIONS.values() if grid.get((neighbour := direction.move(robot))) != '#' and neighbour not in robots]
            for move_to in can_move_to:
                next_robots = list(robots)
                next_robots[i] = move_to
                next_robots = tuple(next_robots)
                result.append(next_robots)
            break
    return result

def get_next_states_broadcast_mode(grid, robots):
    result = []
    for d in ['D', 'R', 'L', 'U']:
        direction = directions.UDLR_DIRECTIONS[d]
        next_robots = list(robots)
        for i, robot in enumerate(robots):
            move_to = direction.move(robot)
            if grid.get(move_to) == '#' or move_to in next_robots:
                # Cannot move
                move_to = robot
            next_robots[i] = move_to

        next_robots = tuple(next_robots)
        result.append(next_robots)
    return result


def solve(grid: g.Grid):

    distances_to_safe_place = get_distances_to_safe_place(grid)

    grid.print()
    initial_robots = tuple(grid.find_cells("@"))
    target_robots = tuple(grid.find_cells("S"))

    fastest = {initial_robots: 0}
    dirty_queue = [(0, initial_robots)]
    dirty = {initial_robots}
    best_solution = None
    while dirty_queue:
        estimated_cost, state = heapq.heappop(dirty_queue)
        dirty.remove(state)
        fastest_to_state = fastest[state]
        if best_solution is not None and fastest_to_state >= best_solution:
            continue
        next_states = get_next_states_broadcast_mode(grid, state)
        for next_state in next_states:
            fastest_to_next_state = fastest.get(next_state)
            new_fastest_to_next_state = fastest_to_state + 1
            if fastest_to_next_state is None or new_fastest_to_next_state < fastest_to_next_state:
                fastest[next_state] = new_fastest_to_next_state
                if next_state == target_robots:
                    best_solution = new_fastest_to_next_state

                if next_state not in dirty:
                    min_steps_remaining = max(distances_to_safe_place[r] for r in next_state)
                    estimated_cost = new_fastest_to_next_state + min_steps_remaining
                    if not best_solution or new_fastest_to_next_state + min_steps_remaining < best_solution:
                        heapq.heappush(dirty_queue, (estimated_cost, next_state))
                        dirty.add(next_state)

    return fastest[target_robots]

# Part 1
total = 1
for grid in grids:
    distances = get_distances_to_safe_place(grid)
    starts = grid.find_cells("@")
    total *= sum(distances[start] for start in starts)
print(total)

# Part 2
total = 1
for grid in grids:
    shortest_path = solve(grid)
    print(shortest_path)
    total *= shortest_path
print(total)

