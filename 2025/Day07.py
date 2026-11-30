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

input = """.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
...............""".splitlines()

aoc_year = 2025
aoc_day = 7
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    return [[char for char in line] for line in input] , input[0].index("S")

def part1():

    map, start = get_data()

    visited = [(0,start)]

    output = 0

    while visited:
        y,x = heapq.heappop(visited)
        if map[y][x] == "|":
            continue
        if map[y][x] == "." or map[y][x] == "S":
            map[y][x] = "|"
            if y == len(map)-1:
                continue
            heapq.heappush(visited,(y+1,x))
            continue
        if map[y][x] == "^":
            output += 1
            map[y][x-1] = "|"
            map[y][x+1] = "|"
            heapq.heappush(visited, (y + 1, x+1))
            heapq.heappush(visited, (y + 1, x-1))

    for line in map:
        print(''.join(line))
    print(f"part 1 answer: {output}")
    return output

def part2():

    grid, start = get_data()

    height = len(grid)
    width = len(grid[0])

    pathes = [[0 for _ in range(width)] for _ in range(height)]
    pathes[0][start] = 1
    output1 = 0

    for y in range(height - 1):
        for x in range(width):
            cnt = pathes[y][x]
            if cnt == 0:
                continue
            cell = grid[y][x]
            if cell == "^":
                output1 += 1
                grid[y][x - 1] = "|"
                pathes[y + 1][x - 1] += cnt
                grid[y][x + 1] = "|"
                pathes[y + 1][x + 1] += cnt
            elif cell == "." or cell == "S":
                grid[y][x] = "|"
                pathes[y + 1][x] += cnt

    output = sum(pathes[-1])
    print(f"part 1 answer: {output1}")
    print(f"part 2 answer: {output}")
    for line in grid:
        print(''.join(line))
    return output
part1()
part2()
aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

