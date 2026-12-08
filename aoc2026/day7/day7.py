#!/usr/bin/python3
# Advent of code 2026 day 7
# See https://adventofcode.com/2026/day/7

import aoc2026.modules as aoc
aoc.download_input("2026", "7")

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

from sympy import Symbol, linsolve, Eq

symbols = {}
def symbol(name):
    return symbols.setdefault(name, Symbol(name))

# Equations
equations = []
for line in lines:
    pos, *rule = line.split()
    if "at" in rule:
        # C is at coords => C == coords
        x, y = (int(i) for i in rule[2].split(","))
        equations.append(Eq(symbol(f"{pos}_x"), x))
        equations.append(Eq(symbol(f"{pos}_y"), y))
    if "from" in rule:
        # C is delta from D => C == D + delta
        dx, dy = tuple(int(i) for i in rule[1].split(","))
        equations.append(Eq(symbol(f"{pos}_x"), symbol(f"{rule[3]}_x") + dx))
        equations.append(Eq(symbol(f"{pos}_y"), symbol(f"{rule[3]}_y") + dy))
    if "between" in rule:
        # C is between A and B => C = A/2 + B/2
        equations.append(Eq(symbol(f"{pos}_x"), symbol(f"{rule[2]}_x") / 2 + symbol(f"{rule[4]}_x") / 2))
        equations.append(Eq(symbol(f"{pos}_y"), symbol(f"{rule[2]}_y") / 2 + symbol(f"{rule[4]}_y") / 2))

vars = list(symbols.values())
for results in linsolve(equations, vars):
    print(results[vars.index(symbols.get("SHOVEL_x"))])
    print(results[vars.index(symbols.get("SHOVEL_y"))])

    print(results[vars.index(symbols.get("X_x"))])
    print(results[vars.index(symbols.get("X_y"))])
