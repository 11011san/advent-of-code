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
from aoc_lube.utils import GRID_NEIGHBORHOODS
import timeit

input = """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.""".splitlines()

aoc_year = 2025
aoc_day = 4
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    return [[char for char in line] for line in input]

def part1():

    output = 0
    map = get_data()

    for y in range(len(map)):
        for x in range(len(map[y])):
            if map[y][x] == "@":
                count = 0
                for dx, dy in GRID_NEIGHBORHOODS[8]:
                    if x+dx < 0 or x+dx >= len(map[0]) or y+dy < 0 or y+dy >= len(map):
                        continue
                    if map[y+dy][x+dx] == "@":
                        count += 1
                if count < 4:
                    output += 1

    print(f"part 1 answer: {output}")
    return output

def part2():

    output = 0
    step_count = 0
    next_map = get_data()
    map = get_data()
    while True:
        for y in range(len(map)):
            for x in range(len(map[y])):
                if map[y][x] == "@":
                    count = 0
                    for dx, dy in GRID_NEIGHBORHOODS[8]:
                        if x+dx < 0 or x+dx >= len(map[0]) or y+dy < 0 or y+dy >= len(map):
                            continue
                        if map[y+dy][x+dx] == "@":
                            count += 1
                    if count < 4:
                        step_count += 1
                        next_map[y][x] = '.'
        if step_count == 0:
            break
        output += step_count
        map= next_map
        next_map = copy.deepcopy(map)
        step_count = 0

    print(f"part 2 answer: {output}")
    return output



def part2_2():

    output = 0
    map = get_data()
    queue = set([(x,y) for y in range(len(map)) for x in range(len(map[y])) if map[y][x] == "@"])
    while queue:
        x,y = queue.pop()
        count = 0
        for dx, dy in GRID_NEIGHBORHOODS[8]:
            if x+dx < 0 or x+dx >= len(map[0]) or y+dy < 0 or y+dy >= len(map):
                continue
            if map[y+dy][x+dx] == "@":
                count += 1
        if count < 4:
            output += 1
            map[y][x] = '.'
            for dx, dy in GRID_NEIGHBORHOODS[8]:
                if x+dx < 0 or x+dx >= len(map[0]) or y+dy < 0 or y+dy >= len(map):
                    continue
                if map[y+dy][x+dx] == "@":
                    queue.add((x+dx,y+dy))

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2_2,True)

timer = timeit.Timer(lambda: part2_2())
elapsed = timer.timeit(1)
print(f'Time taken: {elapsed:.6f} seconds')


timer = timeit.Timer(lambda: part2())
elapsed = timer.timeit(1)
print(f'Time taken: {elapsed:.6f} seconds')

