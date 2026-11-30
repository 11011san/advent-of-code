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

input = """89010123
78121874
87430965
96549874
45678903
32019012
01329801
10456732""".splitlines()

aoc_year = 2024
aoc_day = 10
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    return [[int(height) for height in row] for row in input]

def next_step(x,y,grid,finished):
    if grid[y][x] == 9:
        finished.append((x,y))
        return
    if 0 <= x+1 < len(grid[0]):
        if grid[y][x] +1 == grid[y][x+1]:
            next_step(x+1,y,grid,finished)
    if 0 <= x-1 < len(grid[0]):
        if grid[y][x] +1 == grid[y][x-1]:
            next_step(x-1,y,grid,finished)
    if 0 <= y+1 < len(grid):
        if grid[y][x] +1 == grid[y+1][x]:
            next_step(x,y+1,grid,finished)
    if 0 <= y-1 < len(grid):
        if grid[y][x] +1 == grid[y-1][x]:
            next_step(x,y-1,grid,finished)
    return

def part1():

    grid = get_data()
    starts = []

    for y, line in enumerate(grid):
        for x, height in enumerate(line):
            if height == 0:
                starts.append((x,y))

    output = 0

    for start in starts:
        finished = []
        next_step(start[0],start[1],grid,finished)
        # print(f"{len(finished)}")
        output += len(set(finished))


    print(f"part 1 answer: {output}")
    return output

def part2():

    grid = get_data()
    starts = []

    for y, line in enumerate(grid):
        for x, height in enumerate(line):
            if height == 0:
                starts.append((x,y))

    output = 0

    for start in starts:
        finished = []
        next_step(start[0],start[1],grid,finished)
        # print(f"{len(finished)}")
        output += len(finished)

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

