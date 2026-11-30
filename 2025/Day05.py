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

input = """3-5
10-14
16-20
16-21
14-19
12-18

1
5
8
11
17
32""".splitlines()

aoc_year = 2025
aoc_day = 5
# input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    available = set([])
    fresh = []
    doing_available = False
    for line in input:
        if line == "":
            doing_available = True
            continue
        if doing_available:
            available.add(int(line))
        else:
            s = line.split("-")
            fresh.append([ int(s[0]), int(s[1])])


    return available, fresh

def part1():

    available, fresh = get_data()

    output = 0

    for a in available:
        for f in fresh:
            if f[0] <= a <= f[1]:
                output += 1
                break

    print(f"part 1 answer: {output}")
    return output

def part2():

    available, fresh = get_data()


    output = 0
    start, end = 0,1
    done = []
    for f in fresh:
        empty = False
        for d in done:
            if d[start] <= f[start] and d[end] >= f[end]:
                empty = True
                break
            if not(f[start] <= d[end] <= f[end]) and not(f[start] <= d[start] <= f[end]):
                continue
            if f[start] < d[start] < f[end] or f[end] == d[end]: # 1
                f[end] = d[start]-1
            elif f[start] < d[end] < f[end] or f[start] == f[start]: # 2
                f[start] = d[end]+1
            if f[start] > f[end]:
                empty = True
                break
        if not empty:
            output += f[1] - f[0] +1
            done.append(f)

    print(f"part 2 answer: {output}")
    return output

def part2_2():

    available, fresh = get_data()


    output = 0
    fresh.sort()

    merged = []
    for f in fresh:
        if not merged:
            merged.append(f)
        else:
            last = merged[-1]
            # Check if the current interval overlaps or is adjacent to the last one
            # Since these are integer ranges, [3, 5] and [6, 8] are contiguous.
            if f[0] <= last[1] + 1:
                last[1] = max(last[1], f[1])
            else:
                merged.append(f)

    for m in merged:
        output += m[1] - m[0] + 1

    print(f"part 2 answer: {output}")
    return output

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2_2,True)

