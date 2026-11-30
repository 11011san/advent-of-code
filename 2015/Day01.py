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

input = """()())""".splitlines()

aoc_year = 2015
aoc_day = 1
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    return ""

def part1():

    output = 0
    for char in input[0]:
        output += 1 if char == "(" else -1

    print(f"part 1 answer: {output}")
    return output

def part2():

    output = 0

    output = 0
    for position, char in enumerate(input[0]):
        output += 1 if char == "(" else -1
        if output == -1:
            output = position + 1
            break

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

