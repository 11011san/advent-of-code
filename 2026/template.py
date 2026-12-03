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
from timing import timed

input = """3   4
4   3
2   5
1   3
3   9
3   3""".splitlines()

aoc_year = 2026
aoc_day = 1
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    return ""

@timed
def part1():

    temp = get_data()


    output = 0



    print(f"part 1 answer: {output}")
    return output

@timed
def part2():

    temp = get_data()


    output = 0


    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

