#!/usr/bin/python3
# Advent of code 2026 day 12
# See https://adventofcode.com/2026/day/12
from functools import lru_cache

import networkx as nx

import aoc2026.modules as aoc
from aoc2026.modules import grid as g

aoc.download_input("2026", "12")


def load():
    with open("input.txt") as f:
        blocks = [block.strip() for block in f.read().split("\n\n\n")]
    recursive = {}
    mundane = {}
    for block in blocks:
        parts = [part.strip() for part in block.split("\n\n")]
        symbol = parts[0].split(" ")[1][1]
        recursive[symbol] = g.parse_grid(parts[1])
        mundane[symbol] = g.parse_grid(parts[2])
    return recursive, mundane

# Coordinates system:
# ((outer_x, outer_y), (inner_x, inner_y), ...)

@lru_cache
def shortest_distances_mundane(symbol):
    grid: g.Grid = mundane_rooms[symbol]
    width, height = grid.get_size()
    graph = grid.build_graph(node_factory=lambda coords: tuple([coords]))

    edge_nodes = {c for c in graph.nodes if all(x == 0 for x, y in c) or all(y == 0 for x, y in c) or all(x == width-1 for x, y in c) or all(y == height-1 for x, y in c)}
    return {(source, target): distance
            for source in edge_nodes
            for target, distance in nx.shortest_path_length(graph, source=source, target=None, weight="distance").items()
            if source != target and target in edge_nodes}

@lru_cache(maxsize=10000)
def shortest_distances_recursive(symbol: str, expansions: int):

    if expansions == 0:
        return shortest_distances_mundane(symbol)

    grid = recursive_rooms[symbol]
    graph = nx.Graph()
    width, height = grid.get_size()

    # Set up connections within each sub-room
    for y in range(height):
        for x in range(width):
            nested_symbol = grid[(x, y)]
            nested_distances = shortest_distances_recursive(nested_symbol, expansions - 1)
            for (nested_coord1, nested_coord2), d in nested_distances.items():
                graph.add_edge(((x, y), *nested_coord1), ((x, y), *nested_coord2), distance=d)

    # Connect together edge nodes from adjacent rooms
    for coord in list(graph.nodes):
        (x, y), *nested_coord = coord
        if all(n_x == 0 for n_x, n_y in nested_coord) and x > 0:
            graph.add_edge(coord, ((x - 1, y), *[(width - 1, n_y) for n_x, n_y in nested_coord]), distance=1)
        if all(n_x == width - 1 for n_x, n_y in nested_coord) and x < width - 1:
            graph.add_edge(coord, ((x + 1, y), *[(0, n_y) for n_x, n_y in nested_coord]), distance=1)
        if all(n_y == 0 for n_x, n_y in nested_coord) and y > 0:
            graph.add_edge(coord, ((x, y - 1), *[(n_x, height - 1) for n_x, n_y in nested_coord]), distance=1)
        if all(n_y == height - 1 for n_x, n_y in nested_coord) and y < height - 1:
            graph.add_edge(coord, ((x, y + 1), *[(n_x, 0) for n_x, n_y in nested_coord]), distance=1)

    edge_nodes = {c for c in graph.nodes if all(x == 0 for x, y in c) or all(y == 0 for x, y in c) or all(x == width-1 for x, y in c) or all(y == height-1 for x, y in c)}
    return {(source, target): distance
            for source in edge_nodes
            for target, distance in nx.shortest_path_length(graph, source=source, target=None, weight="distance").items()
            if source != target and target in edge_nodes}

def shortest_distance_left_to_right(shortest_distances, width):
    return min(d for (n1, n2), d in shortest_distances.items() if all(x == 0 for x, y in n1) and all(x == width-1 for x, y in n2))

def part1(symbol, expansions):
    shortest_distances = shortest_distances_recursive(symbol, expansions)
    return shortest_distance_left_to_right(shortest_distances, width=recursive_rooms['T'].get_width())

recursive_rooms, mundane_rooms = load()
print(part1('T', 9))
