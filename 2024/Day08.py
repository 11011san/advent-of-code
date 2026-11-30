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

input = """............
........0...
.....0......
.......0....
....0.......
......A.....
............
............
........A...
.........A..
............
............""".splitlines()

aoc_year = 2024
aoc_day = 8
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    nodes = {}
    maxX = len(input[0])
    maxY = len(input)
    for y in range(0,maxY):
        for x in range(0,maxY):
            pos = input[y][x]
            if pos == ".":
                continue
            if pos not in nodes:
                nodes[pos] = []
            nodes[pos].append((x,y))
    return nodes, maxX, maxY


def part1():

    nodes, maxX, maxY = get_data()

    ant_nodes = set()

    for freq in nodes:
        pos_list = nodes[freq]
        for i in range(0,len(pos_list)):
            for j in range(i+1,len(pos_list)):
                dx = pos_list[i][0] - pos_list[j][0]
                dy = pos_list[i][1] - pos_list[j][1]
                ant_node = (pos_list[i][0] + dx, pos_list[i][1] + dy)
                if 0 <= ant_node[0] < maxX and 0 <= ant_node[1] < maxY:
                    ant_nodes.add(ant_node)
                ant_node = (pos_list[j][0] - dx,pos_list[j][1] - dy)
                if 0 <= ant_node[0] < maxX and 0 <= ant_node[1] < maxY:
                    ant_nodes.add(ant_node)
        print(f"freq {freq} has {len(ant_nodes)} anti nodes")

    print(f"part 1 answer: {len(ant_nodes)}")
    return len(ant_nodes)

def add(x,y,dx,dy,max_x,max_y,ant_nodes):
    for n in range(0, max_x):
        ant_node = (x + dx * n, y + dy * n)
        if 0 <= ant_node[0] < max_x and 0 <= ant_node[1] < max_y:
            ant_nodes.add(ant_node)
        else:
            return
    assert False, "off grid"

def part2():

    nodes, maxX, maxY = get_data()

    ant_nodes = set()

    for freq in nodes:
        pos_list = nodes[freq]
        for i in range(0,len(pos_list)):
            for j in range(i+1,len(pos_list)):
                dx = pos_list[i][0] - pos_list[j][0]
                dy = pos_list[i][1] - pos_list[j][1]
                add(pos_list[i][0], pos_list[i][1],dx,dy,maxX,maxY,ant_nodes )
                add(pos_list[j][0], pos_list[j][1],dx*-1,dy*-1,maxX,maxY,ant_nodes )

    print(f"part 2 answer: {len(ant_nodes)}")
    return len(ant_nodes)

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

