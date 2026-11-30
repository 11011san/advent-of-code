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

input = """^v^v^v^v^v""".splitlines()

aoc_year = 2015
aoc_day = 3
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    return ""

def part1():

    viseted = set()
    position = (0,0)
    viseted.add(position)
    for direction in input[0]:
        if direction == ">":
            position = (position[0]+1,position[1])
        elif direction == "<":
            position = (position[0]-1,position[1])
        elif direction == "^":
            position = (position[0],position[1]+1)
        else:
            position = (position[0],position[1]-1)
        viseted.add(position)

    output = len(viseted)

    print(f"part 1 answer: {output}")
    return output

def part2():

    viseted = set()
    positionS = (0,0)
    positionR = positionS
    viseted.add(positionS)
    santa = True
    for direction in input[0]:
        if santa:
            position = positionS
        else:
            position = positionR
        if direction == ">":
            position = (position[0]+1,position[1])
        elif direction == "<":
            position = (position[0]-1,position[1])
        elif direction == "^":
            position = (position[0],position[1]+1)
        else:
            position = (position[0],position[1]-1)
        viseted.add(position)
        if santa:
            positionS = position
        else:
            positionR = position
        santa = not santa

    output = len(viseted)


    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

