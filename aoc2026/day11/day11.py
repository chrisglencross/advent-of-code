#!/usr/bin/python3
# Advent of code 2026 day 11
# See https://adventofcode.com/2026/day/11
import functools
import re
from dataclasses import dataclass

import aoc2026.modules as aoc

aoc.download_input("2026", "11")

with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]


@dataclass
class Condition:
    condition: str
    arg: int

    def test(self, acc: int):
        match self.condition:
            case '<':
                return acc < self.arg
            case '>':
                return acc > self.arg
            case _:
                raise f"Bad operator {self.condition}"


@dataclass
class Range:
    start: int
    end: int

    def __post_init__(self):
        assert self.end > self.start

    def split(self, condition: Condition | None) -> tuple[Range | None, Range | None]:
        if not condition:
            return self, None

        start_eval = condition.test(self.start)
        end_eval = condition.test(self.end-1)

        if start_eval and end_eval:
            return self, None
        elif not start_eval and not end_eval:
            return None, self

        if condition.condition == '<':
            r0, r1 = Range(self.start, condition.arg), Range(condition.arg, self.end)
        else:
            r0, r1 = Range(self.start, condition.arg + 1), Range(condition.arg + 1, self.end)

        if start_eval:
            return r0, r1
        else:
            return r1, r0

    def apply_op(self, op: AddOp | SubtractOp):
        mapped_start = op.apply(self.start)
        mapped_end = op.apply(self.end)
        if mapped_start < mapped_end:
            return Range(mapped_start, mapped_end)
        else:
            return Range(mapped_end, mapped_start)


@dataclass
class AddOp:
    arg: int
    condition: Condition | None

    def apply(self, acc: int) -> int:
        return acc + self.arg if self.condition is None or self.condition.test(acc) else acc

    def reverse(self, acc_out: Range) -> list[Range]:
        out_true, out_false = acc_out.split(self.condition)

        in_start = acc_out.start - self.arg
        in_end = acc_out.end - self.arg

        if in_start <= in_end:
            in_range = Range(in_start, in_end)
        else:
            in_range = Range(in_end, in_start)

        in_true, in_false = in_range.split(self.condition)
        return [n for n in [out_false, in_true] if n is not None]


@dataclass
class SubtractOp:
    arg: int
    condition: Condition | None

    def apply(self, acc: int):
        return self.arg - acc if self.condition is None or self.condition.test(acc) else acc

    def reverse(self, acc_out: Range) -> list[Range]:

        out_true, out_false = acc_out.split(self.condition)

        in_end =  self.arg - acc_out.start + 1
        in_start = self.arg - (acc_out.end - 1)
        in_range = Range(in_start, in_end)

        in_true, in_false = in_range.split(self.condition)
        return [n for n in [out_false, in_true] if n is not None]


def parse_line(line):
    if m := re.match(r"^acc = acc \+ ([^ ]+)( if acc ([<>]) ([^ ]+))?$", line.strip()):
        value = int(m.group(1))
        if (condition_op := m.group(3)) and (condition_value := m.group(4)):
            return AddOp(value, Condition(condition_op, int(condition_value)))
        else:
            return AddOp(value, None)

    if m := re.match(r"^acc = ([^ ]+) - acc( if acc ([<>]) ([^ ]+))?$", line.strip()):
        value = int(m.group(1))
        if (condition_op := m.group(3)) and (condition_value := m.group(4)):
            return SubtractOp(value, Condition(condition_op, int(condition_value)))
        else:
            return SubtractOp(value, None)

    raise f"Bad line {line}"


def part1(lines, acc) -> int:
    return functools.reduce(lambda acc, line: parse_line(line).apply(acc), lines, acc)


# Part 1
print(part1(lines, 2026))

def merge_ranges(new_accs: list[Range]):
    accs = []
    new_accs.sort(key=lambda r: r.start)
    new_acc = new_accs.pop(0)
    while new_accs:
        n = new_accs.pop(0)
        if n.start <= new_acc.end:
            new_acc = Range(new_acc.start, max(new_acc.end, n.end))
        else:
            accs.append(new_acc)
            new_acc = n
    accs.append(new_acc)
    return accs

# Part 2
accs: list[Range] = [Range(2026, 2027)]
lines_so_far = []
for line in reversed(lines):
    new_accs: list[Range] = list()
    for acc in accs:
        i = parse_line(line)
        new_accs.extend(i.reverse(acc))
    accs = merge_ranges(new_accs)
print(sum(r.end - r.start for r in accs))

