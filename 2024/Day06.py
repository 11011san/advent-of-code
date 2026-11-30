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

from numpy.f2py.auxfuncs import throw_error

input = """....#.....
.........#
..........
..#.......
.......#..
..........
.#..^.....
........#.
#.........
......#...""".splitlines()

aoc_year = 2024
aoc_day = 6
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    for y in range(0,len(input)):
        if "^" in input[y]:
            return input[y].find("^"), y

    assert False, "Didn't find start"

def add(point, direction):
    return point[0] + direction[0], point[1] + direction[1]

def rota_90(direction):
    if direction == (0,-1):
        return 1,0
    elif direction == (1,0):
        return 0, 1
    elif direction == (0,1):
        return -1, 0
    elif direction == (-1,0):
        return 0, -1
    assert False, "not a direction"

def off_grid(position,input):
    return not ( 0 <= position[0] < len(input[0])) or not ( 0 <= position[1] < len(input))

def blocked( position ,input):
    if off_grid(position,input):
        return False
    return "#" == input[position[1]][position[0]]

def part1():

    current = get_data()
    direction = (0,-1)
    points = set()

    while not off_grid(current,input):
        points.add(current)
        next = add(current,direction)
        while blocked(next,input):
            direction = rota_90(direction)
            next = add(current,direction)
        current = next

    print(f"part 1 answer: {len(points)}")
    return len(points)

def has_loop(start, input):
    direction = (0, -1)
    points = set()
    current = start
    while not off_grid(current,input):
        points.add((current, direction))
        next = add(current, direction)
        while blocked(next, input):
            direction = rota_90(direction)
            next = add(current, direction)

        if (next, direction) in points:
            return True
        current = next
    return False

def part2():

    start = get_data()

    current = get_data()
    direction = (0,-1)
    points = set()

    while not off_grid(current,input):
        points.add(current)
        next = add(current,direction)
        while blocked(next,input):
            direction = rota_90(direction)
            next = add(current,direction)
        current = next

    output = 0
    for x, y in points:
        if input[y][x] == ".":
            test = input.copy()
            test[y] = test[y][:x] + "#" + test[y][x + 1:]
            if has_loop(start,test):
                output += 1

    print(f"part 2 answer: {output}")
    return output

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

