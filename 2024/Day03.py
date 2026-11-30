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

# input = """xmul(2,4)&mul[3,7]!^don't()_mul(5,5)+mul(32,64](mul(11,8)undo()?mul(8,5))"""

aoc_year = 2024
aoc_day = 3
input = aoc_lube.fetch(aoc_year,aoc_day)


def part1():

    p = re.compile(r"mul\((\d+),(\d+)\)")
    muls = p.findall(input)

    output = 0

    for pair in muls:
        output += int(pair[0]) * int(pair[1])


    print(f"part 1 answer: {output}")
    return output

def part2():

    clean = re.sub(r"don't\(\).+?do\(\)","",input.replace("\n","_"))

    p = re.compile(r"mul\((\d+),(\d+)\)")
    muls = p.findall(clean)

    output = 0

    for pair in muls:
        output += int(pair[0]) * int(pair[1])

    print(f"part 2 answer: {output}")
    return output

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

