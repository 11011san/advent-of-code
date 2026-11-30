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

input = """190: 10 19
3267: 81 40 27
83: 17 5
156: 15 6
7290: 6 8 6 15
161011: 16 10 13
192: 17 8 14
21037: 9 7 18 13
292: 11 6 16 20""".splitlines()

aoc_year = 2024
aoc_day = 7
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    equations = []

    for line in input:
        brack1 = line.split(":")
        ans = int(brack1[0])
        values = list(map(int,brack1[1][1:].split(" ")))
        equations.append((ans,values))
    return equations

def solve(ans,values,running):
    if len(values) == 0:
        return ans == running
    new_vales = values.copy()
    val = new_vales.pop(0)
    if solve(ans,new_vales,running+val):
        return True
    if solve(ans,new_vales,running*val):
        return True
    return False

def part1():

    equations = get_data()
    output = 0

    for eq in equations:
        ans = eq[0]
        values = eq[1]
        if solve(ans,values[1:],values.copy().pop(0)):
            output += ans

    print(f"part 1 answer: {output}")
    return output

def solve2(ans,values,running):
    if len(values) == 0:
        return ans == running
    new_vales = values.copy()
    val = new_vales.pop(0)
    if solve2(ans,new_vales,running+val):
        return True
    if solve2(ans,new_vales,running*val):
        return True
    if solve2(ans,new_vales,int(f"{running}{val}")):
        return True
    return False

def part2():

    equations = get_data()
    output = 0

    for eq in equations:
        ans = eq[0]
        values = eq[1]
        if solve2(ans,values[1:],values.copy().pop(0)):
            output += ans

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

