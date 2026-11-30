import copy
import json
import re
import heapq
import sys
import uuid

import networkx
import networkx as nx
import sympy as sp
import aoc_lube
import collections
import functools
import math
from aoc_lube import utils
from sympy.physics.units import length

input = """029A
980A
179A
456A
379A""".splitlines()

aoc_year = 2024
aoc_day = 21


input = aoc_lube.fetch(aoc_year, aoc_day).splitlines()


def arrow_pad(pos):
    if pos == "<":
        return ["v"]
    elif pos == ">":
        return ["A", "v"]
    elif pos == "^":
        return ["v", "A"]
    elif pos == "v":
        return ["<", "^", ">"]
    elif pos == "A":
        return [">", "^"]
    else:
        assert False, "bad pos"


def number_pad(pos):
    if pos == "7":
        return ["4", "8"]
    if pos == "8":
        return ["7", "5", "9"]
    if pos == "9":
        return ["8", "6"]
    if pos == "4":
        return ["7", "5", "1"]
    if pos == "5":
        return ["4", "8", "6", "2"]
    if pos == "6":
        return ["5", "9", "3"]
    if pos == "1":
        return ["4", "2"]
    if pos == "2":
        return ["1", "5", "3", "0"]
    if pos == "3":
        return ["2", "6", "A"]
    if pos == "0":
        return ["2", "A"]
    if pos == "A":
        return ["3", "0"]
    else:
        assert False, "bad pos"

def number_pad_step(sours, target):
    if sours == "7":
        if target == "4":
            return "v"
        if target == "8":
            return ">"
        assert False, "bad target"
    if sours == "8":
        if target == "7":
            return "<"
        if target == "5":
            return "v"
        if target == "9":
            return ">"
        assert False, "bad target"
    if sours == "9":
        if target == "8":
            return "<"
        if target == "6":
            return "v"
        assert False, "bad target"
    if sours == "4":
        if target == "7":
            return "^"
        if target == "5":
            return ">"
        if target == "1":
            return "v"
        assert False, "bad target"
    if sours == "5":
        if target == "4":
            return "<"
        if target == "8":
            return "^"
        if target == "6":
            return ">"
        if target == "2":
            return "v"
        assert False, "bad target"
    if sours == "6":
        if target == "5":
            return "<"
        if target == "9":
            return "^"
        if target == "3":
            return "v"
        assert False, "bad target"
    if sours == "1":
        if target == "4":
            return "^"
        if target == "2":
            return ">"
        assert False, "bad target"
    if sours == "2":
        if target == "1":
            return "<"
        if target == "5":
            return "^"
        if target == "3":
            return ">"
        if target == "0":
            return "v"
        assert False, "bad target"
    if sours == "3":
        if target == "2":
            return "<"
        if target == "6":
            return "^"
        if target == "A":
            return "v"
        assert False, "bad target"
    if sours == "0":
        if target == "2":
            return "^"
        if target == "A":
            return ">"
        assert False, "bad target"
    if sours == "A":
        if target == "3":
            return "^"
        if target == "0":
            return "<"
        assert False, "bad target"
    else:
        assert False, "bad source"


G_pad = nx.Graph()
for R in [">", "<", "^", "v", "A"]:
    for R2 in arrow_pad(R):
        if not G_pad.has_edge(R, R2):
            G_pad.add_edge(R, R2)
G_num = nx.Graph()
for R in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "A"]:
    for R2 in number_pad(R):
        if not G_pad.has_edge(R, R2):
            G_num.add_edge(R, R2)

@functools.lru_cache(maxsize=None)
def get_paths(start, end, gridname):
    G = G_pad if gridname == "PAD" else G_num
    return nx.all_shortest_paths(G, start, end)

def get_directions(path):
    directions = []
    for i in range(len(path) - 1):
        directions.append(number_pad_step(path[i],path[i + 1]))
    return directions

def get_steps(code,depth):
    pos = "A"
    length = 0
    for ch in code:
        length += min([min_pad_length(tuple(get_directions(path)), depth)  for path in get_paths(pos,ch,"NUM")])
        pos = ch
    return length

@functools.lru_cache(maxsize=None)
def min_pad_length(path,depth):
    if depth == 0:
        return len(path)
    pos = path[0]
    length = 0
    for ch in path[1:]:
        length += min([min_pad_length(tuple(path_pad) , depth - 1) for path_pad in get_paths(pos,ch,"PAD")])
        pos = ch
    return length

def part1():
    output = 0
    for code in input:
        output += get_steps(code,2)*(int(code[:-1]))

    print(f"part 1 answer: {output}")
    return output


def part2():

    output = 0
    for code in input:
        output += get_steps(code,25)*(int(code[:-1]))

    print(f"part 2 answer: {output}")
    return output

part1()
aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
