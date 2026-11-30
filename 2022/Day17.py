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
from aoc_lube.utils import Vec2

input = """>>><<><>><<<>><>>><<<>>><<<><<<>><>><<>>"""

aoc_day = 17
aoc_year = 2022
input = aoc_lube.fetch(aoc_year, aoc_day)

rocks = [[Vec2(0, 0), Vec2(0, 1), Vec2(0, 2), Vec2(0, 3)],  # -
         [Vec2(1, 0), Vec2(1, 1), Vec2(1, 2), Vec2(0, 1), Vec2(2, 1)],  # +
         [Vec2(0, 0), Vec2(0, 1), Vec2(0, 2), Vec2(1, 2), Vec2(2, 2)],  # _|
         [Vec2(0, 0), Vec2(1, 0), Vec2(2, 0), Vec2(3, 0)],  # |
         [Vec2(0, 0), Vec2(0, 1), Vec2(1, 1), Vec2(1, 0)]  # #
         ]


def get_current():
    return [Vec2(0, -1) if ch == "<" else Vec2(0, 1) for ch in input]


def part1():
    output = hight_after(2022)

    print(f"part 1 answer: {output}")
    return output


def hight_after(steps):
    currents = get_current()
    rock_i = 0
    height = 0
    width = 7
    current_i = 0
    fixed = set()
    check_repeat = {}
    while rock_i < steps:
        if current_i//len(currents)>2 and (rock_i % len(rocks),current_i % len(currents)) in check_repeat:
            break
        check_repeat[(rock_i % len(rocks),current_i % len(currents))] = (rock_i, height)

        locked = False
        rock = [pos + Vec2(height + 4, 2) for pos in rocks[rock_i % len(rocks)]]
        rock_i += 1
        while not locked:
            current = currents[current_i % len(currents)]
            current_i += 1
            rock_temp = []
            shift = True
            for pos in rock:
                check = pos + current
                if not (0 <= check.x < width):
                    shift = False
                    break
                if check in fixed:
                    shift = False
                    break
                rock_temp.append(check)
            if shift:
                rock = rock_temp
            rock_temp = []
            for pos in rock:
                check = pos + Vec2(-1, 0)
                if check.y <= 0:
                    locked = True
                    break
                if check in fixed:
                    locked = True
                    break
                rock_temp.append(check)
            if locked:
                fixed.update(rock)
            else:
                rock = rock_temp
        height = max(max(pos.y for pos in rock), height)
    if rock_i == steps:
        return height
    r0 = check_repeat[(rock_i % len(rocks), current_i % len(currents))][0]
    h0 = check_repeat[(rock_i % len(rocks), current_i % len(currents))][1]
    r1 = rock_i
    h1 = height
    t1 = (steps - r0) // (r1 - r0)
    remainder = steps-(t1*(r1-r0)+r0)
    remainder_height = -1
    for p in check_repeat:
        if check_repeat[p][0] == r0 + remainder:
            remainder_height = check_repeat[p][1]
            break
    assert remainder_height != -1
    return (h1-h0)*t1 + remainder_height

def part2():
    output = hight_after(1000000000000)

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
print("-------")
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
