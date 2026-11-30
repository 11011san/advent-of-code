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
import hashlib

input = """abcdef""".splitlines()

aoc_year = 2015
aoc_day = 4
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    return ""

def computeMD5hash(string):
    m = hashlib.md5()
    m.update(string.encode('utf-8'))
    md5string=m.digest()
    return ''.join(format(x, '02x') for x in md5string)

def part1():

    output = 1
    while True:
        result = computeMD5hash(input[0] + str(output)).startswith("00000")
        if result:
            break
        output += 1

    print(f"part 1 answer: {output}")
    return output

def part2():


    output = 1
    while True:
        result = computeMD5hash(input[0] + str(output)).startswith("000000")
        if result:
            break
        output += 1

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

