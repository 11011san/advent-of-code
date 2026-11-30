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

input = """turn on 0,0 through 999,999
toggle 0,0 through 999,0
turn off 499,499 through 500,500""".splitlines()

aoc_year = 2015
aoc_day = 6
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    instructions = []
    for line in input:
        if line.startswith("turn on "):
            m = re.findall(r'turn on (\d+),(\d+) through (\d+),(\d+)', line)
            instructions.append(("on",m[0][0],m[0][1],m[0][2],m[0][3]))
        elif line.startswith("turn off "):
            m = re.findall(r'turn off (\d+),(\d+) through (\d+),(\d+)', line)
            instructions.append(("off",m[0][0],m[0][1],m[0][2],m[0][3]))
        elif line.startswith("toggle "):
            m = re.findall(r'toggle (\d+),(\d+) through (\d+),(\d+)', line)
            instructions.append(("toggle",m[0][0],m[0][1],m[0][2],m[0][3]))

    return instructions

def printGrid(grid, gray=False):
    scale = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/´\\|()1{}[]?-_+~<>i!lI;:,\"^`'."[::-1]
    for row in grid:
        print(''.join([scale[cell] if gray else 'X' if cell else '.' for cell in row]))
def part1():

    instructions = get_data()

    grid = [[False for x in range(1000)] for y in range(1000)]

    for instruction in instructions:
        for x in range(int(instruction[1]),int(instruction[3])+1):
            for y in range(int(instruction[2]),int(instruction[4])+1):
                grid[x][y] = not grid[x][y] if instruction[0] == "toggle" else True if instruction[0] == "on" else False
    printGrid(grid)
    output = sum([sum(x) for x in grid])
    print(f"part 1 answer: {output}")
    return output

def part2():

    instructions = get_data()

    grid = [[0 for x in range(1000)] for y in range(1000)]

    for instruction in instructions:
        for x in range(int(instruction[1]),int(instruction[3])+1):
            for y in range(int(instruction[2]),int(instruction[4])+1):
                if instruction[0] == "on":
                    grid[x][y] += 1
                elif instruction[0] == "off":
                    grid[x][y] -= 1
                elif instruction[0] == "toggle":
                    grid[x][y] += 2
                if grid[x][y] < 0:
                    grid[x][y] = 0
    printGrid(grid,True)
    m = max([max(x) for x in grid])
    print(f"max: {m}")
    mi = min([min(x) for x in grid])
    print(f"min: {mi}")
    output = sum([sum(x) for x in grid])


    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

# part1()
# part2()