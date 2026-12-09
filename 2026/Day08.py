import copy
import json
import re
import heapq
import sys
import uuid
from itertools import count
from math import sqrt

import sympy as sp
import aoc_lube
import collections
import functools
import math
from aoc_lube import utils
from sympy.core.intfunc import isqrt

from timing import timed

input = """Seed: abcde
Password start: 60
Password length: 8""".splitlines()

aoc_year = 2026
aoc_day = 8
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    seed = input[0].split(": ")[1]
    start = int(input[1].split(": ")[1])
    length = int(input[2].split(": ")[1])

    return seed, start, length

@timed
def part1():

    seed, start, length = get_data()
    step = 1
    while len(seed) < start+length:
        seed = seed[1:] + seed[:step][::-1]
        start -= 1
        step += 1
    output = seed[start-1:start-1+length]

    if output == "dceacbed":
        print("decoded corect example anser")

    print(f"part 1 answer: {output}")
    return output

@timed
def part2():

    seed, start, length = get_data()
    start += 100000000000000
    step = 1
    while len(seed) < start+length:
        seed = seed[1:] + seed[:step][::-1]
        start -= 1
        step += 1
    output = seed[start-1:start-1+length]




    print(f"part 2 answer: {output}")
    return output

@timed
def part11():

    seed, start, length = get_data()
    seed_length = len(seed)
    output = ""
    for target in range(start, start+length):
        i = target-1
        while i >= seed_length:
            n = (1+isqrt(8*(i-seed_length)+1))//2
            k = i - seed_length - (n*(n-1))//2
            i = n*2-2-k
        output += seed[i]


    print(f"part 1 answer: {output}")
    return output
@timed
def part21():

    seed, start, length = get_data()
    start += 100000000000000
    seed_length = len(seed)
    output = ""
    for target in range(start, start+length):
        i = target-1
        while i >= seed_length:
            n = (1+isqrt(8*(i-seed_length)+1))//2
            k = i - seed_length - (n*(n-1))//2
            i = n*2-2-k
        output += seed[i]


    print(f"part 1 answer: {output}")
    return output
part11()
# aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part21,True)

