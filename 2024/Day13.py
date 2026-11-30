import copy
import json
import re
import heapq
import sys
import uuid
import sympy as sp
import aoc_lube
from aoc_lube import utils
import collections
import functools
import math


input = """Button A: X+94, Y+34
Button B: X+22, Y+67
Prize: X=8400, Y=5400

Button A: X+26, Y+66
Button B: X+67, Y+21
Prize: X=12748, Y=12176

Button A: X+17, Y+86
Button B: X+84, Y+37
Prize: X=7870, Y=6450

Button A: X+69, Y+23
Button B: X+27, Y+71
Prize: X=18641, Y=10279""".splitlines()

aoc_year = 2024
aoc_day = 13
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    machines = []
    for machine in utils.chunk(input,4):
        m = {}
        num = re.findall(r"(-?\d+)",machine[0])
        m["A"] = utils.Vec2(int(num[1]),int(num[0]))
        num = re.findall(r"(-?\d+)",machine[1])
        m["B"] = utils.Vec2(int(num[1]),int(num[0]))
        num = re.findall(r"(-?\d+)",machine[2])
        m["P"] = utils.Vec2(int(num[1]),int(num[0]))
        machines.append(m)

    return machines

def part1():

    machines = get_data()

    output = 0

    for machine in machines:
        press = find_presses(machine["A"],machine["B"],machine["P"])
        if press:
            output += (press[0]*3)+press[1]

    print(f"part 1 answer: {output}")
    return output

def find_presses(a, b, p):
    bt = (p.y * a.x - p.x * a.y) / (b.y*a.x - b.x*a.y)
    at = (p.x - bt * b.x) / a.x
    if at.is_integer() and bt.is_integer():
        return int(at), int(bt)
    print(f"bt: {bt} at: {at}")
    return None

def part2():

    machines = get_data()

    output = 0
    i = 1

    for machine in machines:
        machine["P"] = utils.Vec2( machine["P"].y+10000000000000,machine["P"].x+10000000000000)
        press = find_presses(machine["A"],machine["B"],machine["P"])
        if press:
            output += (press[0]*3)+press[1]
        i+=1

    print(f"part 2 answer: {output}")
    return output

part1()

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

