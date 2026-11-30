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

input = """ugknbfddgicrmopn
aaa
jchzalrnumimnmhp
haegwjzuvuyypxyu
dvszwmarrgswjxmb""".splitlines()

aoc_year = 2015
aoc_day = 5
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    return input

def part1():

    files = get_data()

    output = 0

    for file in files:
        if not re.search(r"[aeiou].*[aeiou].*[aeiou]", file): continue
        if not re.search(r"(.)\1", file): continue
        if re.search(r"(ab|cd|pq|xy)", file): continue
        output += 1

    print(f"part 1 answer: {output}")
    return output

def part2():
    files = get_data()

    output = 0

    for file in files:
        if not re.search(r"(..).*\1", file): continue
        if not re.search(r"(.).\1", file): continue
        output += 1

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)
