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

input = """2,2,2
1,2,2
3,2,2
2,1,2
2,3,2
2,2,1
2,2,3
2,2,4
2,2,6
1,2,5
3,2,5
2,1,5
2,3,5""".splitlines()

aoc_day = 18
aoc_year = 2022
# input = aoc_lube.fetch(aoc_year, aoc_day).splitlines()

def get_data():
    xs,ys,zs = {},{},{}
    for line in input:
        x,y,z = line.split(",")
        xs.setdefault(x,[]).append((x,y,z))
        ys.setdefault(y,[]).append((x,y,z))
        zs.setdefault(z,[]).append((x,y,z))

    return xs,ys,zs

def part1():

    temp = get_data()


    output = 0



    print(f"part 1 answer: {output}")
    return output

def part2():

    temp = get_data()


    output = 0


    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
print("-------")
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

