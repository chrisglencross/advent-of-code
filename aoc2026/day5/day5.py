#!/usr/bin/python3
# Advent of code 2026 day 5
# See https://adventofcode.com/2026/day/5
import functools
import itertools

def digit(d, i):
    return str(d) if i == '0' else i + str(d)

def bksp(i: str):
    return "0" if len(i) == 1 else i[0:-1]

def oct_button(i):
    return f"{int(i):o}"

def div(d, i):
    return str(int(i)//d)

def mul(d, i):
    return str(int(i)*d)

def replace(d1, d2, i: str):
    return i.replace(str(d1), str(d2))

buttons = {
    "9": lambda i: digit(9, i),
    "bksp": bksp,
    "oct": oct_button,
    "1->9": lambda i: replace(1, 9, i),
    "4": lambda i: digit(4, i),
    "/3": lambda i: div(3, i),
    "*7": lambda i: mul(7, i),
    "*9": lambda i: mul(9, i),
    "0->7": lambda i: replace(0, 7, i)
}

def press_button(display: str, b, max_digits=None):
    result = buttons[b](display)
    return display if max_digits and len(result) > max_digits else result

part1 = set()
for i in range(0, 4):
    for sequence in itertools.product(buttons.keys(), repeat=i):
        part1.add(functools.reduce(press_button, sequence, initial="0"))
print(sum(int(i) for i in part1))

def add_next(displays: set):
    next_displays = {press_button(display, b, 4) for b in buttons.keys() for display in displays}
    new_displays = next_displays - displays
    displays.update(new_displays)
    return new_displays

part2 = {"0"}
while add_next(part2):
    pass
print(sum(int(i) for i in part2))

