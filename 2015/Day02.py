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

input = """2x3x4
1x1x10""".splitlines()

aoc_year = 2015
aoc_day = 2
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    packages = []
    for line in input:
        packages.append(tuple(map(int,line.split("x"))))
    return packages

def part1():

    packages = get_data()
    output = 0

    for package in packages:
        output += 2*package[0]*package[1] + 2*package[0]*package[2] + 2*package[1]*package[2] + min( (package[0]*package[1] , package[0]*package[2] , package[1]*package[2]))

    print(f"part 1 answer: {output}")
    return output

def part2():

    packages = get_data()
    output = 0

    for package in packages:
        output += ((package[0]+package[1]+package[2]-max(package))*2)+package[0]*package[1]*package[2]


    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

