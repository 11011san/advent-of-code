import copy
import json
import re
import heapq
import sys
import uuid
import sympy as sp
import aoc_lube
import collections
import functools
import math
from aoc_lube import utils
from operator import add

input = """#####
.####
.####
.####
.#.#.
.#...
.....

#####
##.##
.#.##
...##
...#.
...#.
.....

.....
#....
#....
#...#
#.#.#
#.###
#####

.....
.....
#.#..
###..
###.#
###.#
#####

.....
.....
.....
#....
#.#..
#.#.#
#####""".splitlines()

aoc_year = 2024
aoc_day = 25
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    locks = []
    keys = []
    check = [0,0,0,0,0]
    new_item = True
    is_lock = False
    for line in input:
        if line == "":
            check = list(check)
            assert len(check) == 5, "invalid item"
            if is_lock:
                locks.append(check)
            else:
                keys.append(check)
            check = [0,0,0,0,0]
            new_item = True
            continue
        if new_item:
            new_item = False
            if line == "#####":
                is_lock = True
            else:
                is_lock = False
        check = map(add, check, [1 if ch == "#" else 0 for ch in line])

    check = list(check)
    assert len(check) == 5, "invalid item"
    if is_lock:
        locks.append(check)
    else:
        keys.append(check)

    return locks,keys

def part1():

    locks, keys = get_data()
    output = 0

    for key in keys:
        for lock in locks:
            check = list(map(add, key, lock))
            if not list(filter(lambda x: x >  7, check)):
                output += 1

    print(f"part 1 answer: {output}")
    return output

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)

