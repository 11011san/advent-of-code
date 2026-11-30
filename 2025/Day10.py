import copy
import json
import re
import heapq
import sys
import uuid
from itertools import count

import sympy as sp
import aoc_lube
import collections
import functools
import math
from aoc_lube import utils
from sympy.strategies.core import switch
from z3.z3 import *

input = """[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}""".splitlines()

aoc_year = 2025
aoc_day = 10
 input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    mushiness = []
    for line in input:
        switches = [ c == '.' for c in re.findall(r"\[(.*)\]",line)[0]]
        buttons = [ tuple([int(s) for s in b.split(',')]) for b in re.findall(r"\(([\d,]*)\)",line)]
        joltage = [ int(j) for j in re.findall(r"{([\d,]*)}",line)[0].split(',')]
        mushiness.append((switches,buttons,joltage))
    return mushiness


def find_switches(buttons, switches):
    mem = set([switches])
    p = set([switches])
    count = 0
    while True:
        count += 1
        p1 = set()
        for s in p:
            for button in buttons:
                s1 = list(s)
                for i in button:
                    s1[i] = not s1[i]
                s1 = tuple(s1)
                if s1 in mem:
                    continue
                if not False in s1:
                    return count
                p1.add(s1)
                mem.add(s1)
        p = p1


def part1():

    mushiness = get_data()
    output = 0
    for switches, buttons, joltage in mushiness:
        output += find_switches(buttons,tuple(switches))

    print(f"part 1 answer: {output}")
    return output

def find_jolt(buttons, target):
    s = Optimize()
    # Create a variable for each button representing how many times it is pressed
    b_vars = Ints(' '.join([f'b_{i}' for i in range(len(buttons))]))

    # Constraint: Button presses cannot be negative
    for b in b_vars:
        s.add(b >= 0)

    # Constraints: For each index in the target, the sum of button effects must match the target value
    for i in range(len(target)):
        # Sum the variables for all buttons that affect index i
        s.add(Sum([b_vars[j] for j, button in enumerate(buttons) if i in button]) == target[i])

    # Objective: Minimize the total number of button presses
    total = Sum(b_vars)
    s.minimize(total)

    if s.check() == sat:
        return s.model().eval(total).as_long()
    return 0

def part2():

    mushiness = get_data()
    output = 0
    for switches, buttons, joltage in mushiness:
        output += find_jolt(buttons, joltage)

    print(f"part 2 answer: {output}")
    return output

part2()
aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

