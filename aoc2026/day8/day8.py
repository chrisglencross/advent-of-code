#!/usr/bin/python3
# Advent of code 2026 day 8
# See https://adventofcode.com/2026/day/8
import itertools

from bisect import bisect_left


def get_password1(seed, start, length):
    password = list(seed)
    # Iteration 0, password = seed
    for n in itertools.count(1):
        if len(password) > start + length:
            return "".join(password[start-1:start+length-1])
        password = password + list(reversed(password[n-1:n+n-1]))

print(get_password1("fbgqtsvj", 1387, 16))


def get_chunk_starts(seed_length, max_length):
    result = [0]
    for n in itertools.count():
        result.append(seed_length + n*(n+1)//2)
        if result[-1] > max_length:
            break
    return result

def get_coords(p, chunk_starts):
    chunk = bisect_left(chunk_starts, p+1)-1
    return chunk, p-chunk_starts[chunk]

def get_copied_from(p, chunk_starts):
    chunk, offset = get_coords(p, chunk_starts)
    return (chunk-1)*2-offset

def get_password_char(seed, p, chunk_starts):
    while p >= len(seed):
        p = get_copied_from(p, chunk_starts)
    return seed[p]

def get_password2(seed, start, length):
    chunk_starts = get_chunk_starts(len(seed), start+length)
    result = []
    for i in range(start-1, start+length-1):
        result.append(get_password_char(seed, i, chunk_starts))
    return "".join(result)

print(get_password2("fbgqtsvj", 100000000000000+1387, 16))