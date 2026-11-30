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

input = """7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3""".splitlines()

aoc_year = 2025
aoc_day = 9
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    return [tuple(map(int,line.split(","))) for line in input]

def part1():

    red_tiles = get_data()
    largest_area = 0
    for i in range(len(red_tiles)):
        corner1 = red_tiles[i]
        for j in range(i+1,len(red_tiles)):
            corner2 = red_tiles[j]
            area = (max(corner1[0],corner2[0]) - min(corner1[0],corner2[0])+1) * (max(corner1[1],corner2[1]) - min(corner1[1],corner2[1])+1)
            if area > largest_area:
                largest_area = area


    output = largest_area

    print(f"part 1 answer: {output}")
    return output

def part2():

    red_tiles = get_data()
    edges = []
    n_tiles = len(red_tiles)
    queue = []
    largest_area = 0
    for i in range(n_tiles):
        p1 = red_tiles[i]
        p2 = red_tiles[(i + 1) % n_tiles]
        edges.append((p1, p2))
        corner1 = red_tiles[i]
        for j in range(i+1,len(red_tiles)):
            corner2 = red_tiles[j]
            xmin = min(corner1[0],corner2[0])
            xmax = max(corner1[0],corner2[0])
            ymin = min(corner1[1],corner2[1])
            ymax = max(corner1[1],corner2[1])
            area = (xmax-xmin+1) * (ymax-ymin+1)
            heapq.heappush(queue,(area*-1,corner1,corner2,xmin,xmax,ymin,ymax))

    while queue:
        area, corner1, corner2, xmin, xmax, ymin, ymax = heapq.heappop(queue)
        area *= -1

        conflict = False
        for p1, p2 in edges:
            if p1[0] == p2[0]:  # Vertical edge
                ex = p1[0]
                ey1, ey2 = min(p1[1], p2[1]), max(p1[1], p2[1])
                # Strictly between x bounds
                if xmin < ex < xmax:
                    # Overlaps y bounds
                    if max(ymin, ey1) < min(ymax, ey2):
                        conflict = True
                        break
            else:  # Horizontal edge
                ey = p1[1]
                ex1, ex2 = min(p1[0], p2[0]), max(p1[0], p2[0])
                # Strictly between y bounds
                if ymin < ey < ymax:
                    # Overlaps x bounds
                    if max(xmin, ex1) < min(xmax, ex2):
                        conflict = True
                        break

        if conflict:
            continue
        break
    output = area
    print(f"part 2 answer: {output}")
    return output

part2()
aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

