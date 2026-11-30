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

input = """MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX""".splitlines()

aoc_year = 2024
aoc_day = 4
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()


def check_xmas(x,y,dx,dy):
    if (dx == 0 and dy == 0) or not (0 <= x + 3*dx< len(input[0])) or not (0 <= y + 3*dy< len(input)):
        return False
    return input[y][x] == "X" and  input[y+dy][x+dx] == "M" and  input[y+dy*2][x+dx*2] == "A" and  input[y+dy*3][x+dx*3] == "S"

def check_x_mas(x,y):
    if x < 1 or y < 1 or x > len(input[0]) - 2 or y > len(input) - 2:
        return False
    return (
            input[y][x] == "A" and
            ((input[y + 1][x - 1] == "M" and input[y - 1][x + 1] == "S") or
             (input[y + 1][x - 1] == "S" and input[y - 1][x + 1] == "M")) and
            ((input[y - 1][x - 1] == "M" and input[y + 1][x + 1] == "S") or
             (input[y - 1][x - 1] == "S" and input[y + 1][x + 1] == "M"))
    )

def part1():

    output = 0
    directions = [
        (-1, -1), # left,up
        (-1, 0), # left
        (-1, 1), # left, down
        (0, -1), # up
        (0, 1), # down
        (1, -1), # right, up
        (1, 0), # right
        (1, 1) # right, down
    ]

    for y in range(0,len(input)):
        for x in range(0,len(input[0])):
            if input[y][x] == "X":
                for d in directions:
                    if check_xmas(x,y,d[0],d[1]):
                        output += 1


    print(f"part 1 answer: {output}")
    return output

def part2():

    output = 0

    for y in range(1,len(input)-1):
        for x in range(1,len(input[0])-1):
            if input[y][x] == "A":
                if check_x_mas(x,y):
                    output += 1

    print(f"part 2 answer: {output}")
    return output

part1()
part2()
aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

