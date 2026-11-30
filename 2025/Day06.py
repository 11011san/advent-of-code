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

input = """123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  """.splitlines()

aoc_year = 2025
aoc_day = 6
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()


def part1():

    opperators = re.split(r"\s+",input[-1])
    opperators = [x for x in opperators if x != '']
    numbers = [[] for _ in range(len(opperators))]
    for line in input[:-1]:
        temp = re.split(r"\s+",line)
        temp = [int(x) for x in temp if x != '']
        for i in range(len(opperators)):
            numbers[i].append(temp[i])
    output = 0

    for i in range(len(opperators)):
        if opperators[i] == '*':
            output += math.prod(numbers[i])
        else:
            output += sum(numbers[i])

    print(f"part 1 answer: {output}")
    return output

def part2():

    opperators = re.split(r"\s+",input[-1])
    opperators = [x for x in opperators if x != '']
    numbers = [[] for _ in range(len(opperators))]
    problem = len(opperators)-1
    for i in range(len(input[1])-1,-1,-1):
        value = ''.join([l[i] for l in input[:-1]]).strip(' ')
        if value == '':
            problem -= 1
            continue
        numbers[problem].append(int(value))

    output = 0

    for i in range(len(opperators)):
        if opperators[i] == '*':
            output += math.prod(numbers[i])
        else:
            output += sum(numbers[i])

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

