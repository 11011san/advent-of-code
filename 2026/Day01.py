import copy
import json
import queue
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

input = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""".splitlines()

aoc_year = 2026
aoc_day = 1
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    ids = [int(x) for x in input]
    index = {}
    for id in ids:
        if id in index:
            index[id] += 1
        else:
            index[id] = 1
    return [(hits,id) for id, hits in index.items()]

def part1():

    q = get_data()
    heapq.heapify_max(q)
    output = heapq.heappop_max(q)[1] *heapq.heappop_max(q)[1] * heapq.heappop_max(q)[1]

    print(f"part 1 answer: {output}")
    return output

def part2():

    q = get_data()
    heapq.heapify(q)
    output = heapq.heappop(q)[1] *heapq.heappop(q)[1] * heapq.heappop(q)[1]

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

