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
from timing import timed

input = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""".splitlines()

aoc_year = 2026
aoc_day = 9
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    return [ list(lis) for lis in input]

connection_map = {
    (True,True,False,False): "-",
    (False,True,True,False): "7",
    (False,False,True,True): "|",
    (True,False,False,True): "L",
    (True, False, True,False): "F",
    (False,True,False,True): "J"
}
# 4: (Vec2(0, 1), Vec2(0, -1), Vec2(1, 0), Vec2(-1, 0)),

def get_conection(conections):

    if len(conections) == 2:
        paterm = []
        for point in aoc_lube.utils.GRID_NEIGHBORHOODS[4]:
            if (point.x, point.y) in conections:
                paterm.append(True)
            else:
                paterm.append(False)
        return connection_map[tuple(paterm)]

    assert False, "connection char not found"


@timed
def part1():

    bord = get_data()
    q = set([(x,y) for y in range(len(bord)) for x in range(len(bord[0])) if bord[y][x] == "."])
    x_max = len(bord[0])
    y_max = len(bord)



    while q:
        point = q.pop()
        x,y = point
        if bord[y][x] != ".":
            continue
        possible = []
        conections = []
        if 0<=y-1 and bord[y-1][x] == ".":
            possible.append((0,-1))
        if 0<=x-1 and bord[y][x-1] == ".":
            possible.append((-1,0))
        if y+1< y_max and bord[y+1][x] == ".":
            possible.append((0,1))
        if x+1< x_max and bord[y][x+1] == ".":
            possible.append((1,0))
        if len(possible) > 2:
            continue
        if 0<=y-1  and bord[y - 1][x] in  "F|7":
            conections.append((0, - 1))
        if 0<=x-1 and bord[y][x - 1] in "-FL":
            conections.append(( - 1, 0))
        if y+1< y_max and bord[y + 1][x] in "|LJ":
            conections.append((0,  1))
        if x+1< x_max and bord[y][x + 1] in "-J7":
            conections.append(( 1, 0))

        if len(conections) == 2:
            bord[y][x] = get_conection(conections)
            for delta in aoc_lube.utils.GRID_NEIGHBORHOODS[4]:
                if 0<=y+delta.y< y_max and 0<=x+delta.x< x_max and bord[y+delta.y][x+delta.x] == ".":
                    q.add((x+delta.x,y+delta.y))
        elif len(conections) == 1 and len(possible) == 1:
            conections.append(possible[0])
            bord[y][x] = get_conection(conections)
            for delta in aoc_lube.utils.GRID_NEIGHBORHOODS[4]:
                if 0 <= y + delta.y < y_max and 0 <= x + delta.x < x_max and bord[y + delta.y][x + delta.x] == ".":
                    q.add((x + delta.x, y + delta.y))
        elif len(possible) == 2 and len(conections) == 0:
            bord[y][x] = get_conection(possible)
            for delta in aoc_lube.utils.GRID_NEIGHBORHOODS[4]:
                if 0 <= y + delta.y < y_max and 0 <= x + delta.x < x_max and bord[y + delta.y][x + delta.x] == ".":
                    q.add((x + delta.x, y + delta.y))

    base_cost = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
    }
    output = 0

    for y in range(y_max):
        for x in range(x_max):
            if bord[y][x] not in ".#":
                output += base_cost[bord[y][x]]* (1 + x*1000 + y)

    for line in bord:
        print(''.join(line))

    print(f"part 1 answer: {output}")
    return output
@timed
def part2():

    temp = get_data()


    output = 0


    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

