#!/usr/bin/python3
# Advent of code 2026 day 7
# See https://adventofcode.com/2026/day/7
import itertools
import re
from functools import lru_cache
from math import gcd

import aoc2026.modules as aoc
from collections import Counter
aoc.download_input("2026", "7")

from aoc2026.modules import grid as g
from aoc2026.modules import imagegridprinter

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

rules = {}
for line in lines:
    rule_name, *rule = line.split()
    rules.setdefault(rule_name, list()).append(rule)
    if "from" in rule:
        dx, dy = tuple(int(i) for i in rule[1].split(","))
        rules.setdefault(rule[3], list()).append(["is", f"{-dx},{-dy}", "from", rule_name])
    if "between" in rule:
        rules.setdefault(rule[2], list()).append(["is", "beyond", rule[4], "and", rule_name])
        rules.setdefault(rule[4], list()).append(["is", "beyond", rule[2], "and", rule_name])



known_values = {}

def evaluate(rule_name):
    if rule_name in known_values:
        return known_values.get(rule_name)
    value = do_evaluate(rule_name)
    if value:
        print(rule_name, value)
        known_values[rule_name] = value
    return value

def do_evaluate(rule_name):
    # print(rule_name, ignore)
    eval_rules = rules[rule_name]
    for rule in eval_rules:
        if "at" in rule:
            return tuple(int(i) for i in rule[2].split(","))
        if "from" in rule:
            dx, dy = tuple(int(i) for i in rule[1].split(","))
            o = known_values.get(rule[3])
            if o is None:
                continue
            return o[0] + dx, o[1] + dy
        if "between" in rule:
            o0 = known_values.get(rule[2])
            o1 = known_values.get(rule[4])
            if o0 is None or o1 is None:
                continue
            return (o0[0] + o1[1]) // 2, (o0[1] + o1[1]) // 2
        if "beyond" in rule:
            o0 = known_values.get(rule[2])
            o1 = known_values.get(rule[4])
            if o0 is None or o1 is None:
                continue
            return o1[0]*2-o0[0], o1[1]*2-o0[1]
    return None

print(rules["TSWMM"])


for i in range(0, 800):
    # print(i)
    for k in rules.keys():
        evaluate(k)
    value = evaluate('X')
    if value:
        print(value)
        break

unknown_values = set(rules.keys()) - set(known_values.keys())
print(unknown_values)

for f in unknown_values:
    unknown_rules = rules.get(f)
    print(f, unknown_rules)


# print(evaluate("F", list()))
# print(evaluate("C", list()))
#
# print(evaluate("SHOVEL", set()))
#
# print(evaluate("X", set()))
