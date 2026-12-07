import copy
import json
import re
import heapq
import sys
import uuid
from functools import cache

import sympy as sp
import aoc_lube
import collections
import functools
import math

from z3 import *
from aoc_lube import utils
from aoc_lube.utils import Vec2

from timing import timed

input = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""".splitlines()

aoc_year = 2026
aoc_day = 7
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    for line in input:
        line = line.split(" is ")
        if line[0] in dic:
            dic[line[0]].append(line[1])
        else:
            dic[line[0]] = [line[1]]

dic = {}
mem = {}

def instruction(instruct):
    if instruct.startswith("at"):
        found = re.match(r"at (\d+),(\d+)", instruct)
        return utils.Vec2(int(found.groups()[0]),int(found.groups()[1]))
    elif " from " in instruct:
        found = re.match(r"([+-]\d+),([+-]\d+) from ([A-Z]+)", instruct)
        dx, dy, source = found.groups()
        delta = utils.Vec2(int(dx), int(dy))
        source = parse(source)
        if source:
            return source + delta
    elif instruct.startswith("between "):
        found = re.match(r"between ([A-Z]+) and ([A-Z]+)", instruct)
        target1, target2 = found.groups()
        target1 = parse(target1)
        target2 = parse(target2)
        if target1 and target2:
            return  (target1 + target2) //2
    else:
        assert False, f"not a valid instruction: \"{instruct}\" "
    return None

@cache
def parse(target) -> Vec2|None:
    if target not in dic:
        return None
    if len(dic[target])==1:
        return instruction(dic[target][0])
    else:
        for instruct in dic[target]:
            point = instruction(instruct)
            if point:
                return point
    return None


@cache
def parse_failed(target) -> Vec2|None:
    if target in mem:
        return None
    print(target)
    mem[target] = True
    if target in dic:
        if len(dic[target]) == 1:
            mem[dic[target][0]] = True
            point = instruction(dic[target][0])
            if point:
                mem.pop(dic[target][0])
                mem.pop(target)
                return point
        else:
            for instruct in dic[target]:
                mem[instruct] = True
                point = instruction(instruct)
                mem.pop(instruct)
                if point:
                    mem.pop(target)
                    return point

    for p in dic:
        for instruct in dic[p]:
            if instruct in mem:
                continue
            if re.match(f".*\\b{target}\\b.*", instruct):
                base = parse(p)
                if not base:
                    continue
                mem[instruct] = True
                if " from " in instruct:
                    found = re.match(r"([+-]\d+),([+-]\d+) from ([A-Z]+)", instruct)
                    dx, dy, source = found.groups()
                    delta = utils.Vec2(int(dx), int(dy))
                    mem.pop(instruct)
                    mem.pop(target)
                    return base - delta
                elif instruct.startswith("between "):
                    found = re.match(r"between ([A-Z]+) and ([A-Z]+)", instruct)
                    target1, target2 = found.groups()
                    point = None
                    if target1 == target:
                        point = parse(target2)
                    elif target2 == target:
                        point = parse(target1)
                    if not point:
                        mem.pop(target)
                        return None
                    mem.pop(instruct)
                    mem.pop(target)
                    return base*2 - point

    return None


@timed
def part1():

    get_data()

    shovel = parse("SHOVEL")

    output = f"{shovel.y},{shovel.x}"

    print(f"part 1 answer: {output}")
    return output

@timed
def part2():

    get_data()
    var = {}
    E = []
    P = []
    for line in input:
        line = line.split(" is ")
        target = line[0]
        instruct = line[1]

        if target+"_x" not in var:
            P.append(target)
            var[target+"_x"] = Real(target+"_x")
            var[target+"_y"] = Real(target+"_y")

        if instruct.startswith("at"):
            found = re.match(r"at (\d+),(\d+)", instruct)
            E.append( var[target+"_x"] == RealVal(float(found.groups()[0])) )
            E.append( var[target+"_y"] == RealVal(float(found.groups()[1])) )
        elif " from " in instruct:
            found = re.match(r"([+-]\d+),([+-]\d+) from ([A-Z]+)", instruct)
            dx, dy, source = found.groups()
            if source not in var:
                P.append(source)
                var[source+"_x"] = Real(source+"_x")
                var[source+"_y"] = Real(source+"_y")
            E.append( var[target+"_x"] == var[source+"_x"] + RealVal(float(dx)) )
            E.append( var[target+"_y"] == var[source+"_y"] + RealVal(float(dy)) )
        elif instruct.startswith("between "):
            found = re.match(r"between ([A-Z]+) and ([A-Z]+)", instruct)
            target1, target2 = found.groups()
            if target1+"_x" not in var:
                P.append(target1)
                var[target1+"_x"] = Real(target1+"_x")
                var[target1+"_y"] = Real(target1+"_y")
            if target2+"_x" not in var:
                P.append(target2)
                var[target2+"_x"] = Real(target2+"_x")
                var[target2+"_y"] = Real(target2+"_y")
            E.append( var[target+"_x"] == (var[target1+"_x"] + var[target2+"_x"]) / RealVal(2.0) )
            E.append( var[target+"_y"] == (var[target1+"_y"] + var[target2+"_y"]) / RealVal(2.0) )
        else:
            assert False, "Invalid instruction"
    s = Solver()
    s.add(E)
    s.check()
    m = s.model()

    # X = []
    # Y = []
    # for p in P:
    #     x =m[var[p+"_x"]].as_fraction()
    #     y =m[var[p+"_y"]].as_fraction()
    #     X.append(x)
    #     Y.append(y)
    # import matplotlib.pyplot as plt
    # plt.plot(X, Y, 'o')
    # plt.show()

    output = f"{m[var['X_x']].as_long()},{m[var['X_y']].as_long()}"
    print(f"part 2 answer: {output}")
    return output
part1()
part2()
aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

