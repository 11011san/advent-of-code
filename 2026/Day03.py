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

input = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""".splitlines()

aoc_year = 2026
aoc_day = 3
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()
debug = False
def get_data():
    map = [ list(lis) for lis in input]

    return map

def part1():

    map = get_data()
    max_x = len(map[0])
    max_y = len(map)
    output = 0
    for x in range(max_x):
        for y in range(max_y):
            if map[y][x] == '.':
                continue
            for size in range(1,min(max_x-x,max_y-y)):
                if map[y+size][x] == '#' and map[y][x+size] == '#' and map[y+size][x+size] == '#':
                    output += 1

    print(f"part 1 answer: {output}")
    return output

def part2():

    map = get_data()
    max_x = len(map[0])
    max_y = len(map)
    output = 0
    for x in range(max_x):
        for y in range(max_y):
            if map[y][x] == '.':
                continue
            for size in range(1,max(max_x-x,max_y-y)):
                for rotate in range(size):
                    if 0 <= y + size - rotate < max_y and 0<= x-rotate < max_x and 0 <= y+rotate < max_y and 0 <= x + size-rotate < max_x and 0 <= y + size < max_y and 0 <= x + size-rotate*2 < max_x:
                        if map[y + size - rotate][x-rotate] == '#' and map[y+rotate][x + size-rotate] == '#' and map[y + size][x + size-rotate*2] == '#':
                            output += 1
                            if debug:
                                temp = [['.' for _ in range(max_x)] for _ in range(max_y)]
                                temp[y ][x] = '#'
                                temp[y + size - rotate][x-rotate] = '#'
                                temp[y+rotate][x + size-rotate] = '#'
                                temp[y + size][x + size-rotate*2] = '#'
                                print(f' x= {x}, y= {y}, size= {size}, rotate= {rotate}')
                                for row in temp:
                                    print(''.join(row))
                                print('--------\n')



    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

