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
import aoc_lube
from aoc_lube.utils import UnionFind, Vec2

input = """RRRRIICCFF
RRRRIICCCF
VVRRRCCFFF
VVRCCCJFFF
VVVVCJJCFE
VVIVCCJJEE
VVIIICJJEE
MIIIIIJJEE
MIIISIJEEE
MMMISSJEEE""".splitlines()
input = """AAAAAA
AAABBA
AAABBA
ABBAAA
ABBAAA
AAAAAA""".splitlines()

aoc_year = 2024
aoc_day = 12
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()
directions = [
    (-1, 0),  # left
    (0, -1),  # up
    (0, 1),  # down
    (1, 0)  # right
]
def get_area_and_border(x, y, pos):
    pos.append((x, y))
    target = input[y][x]
    max_x = len(input[0])
    max_y = len(input)
    border = 0
    for dx, dy in directions:
        new = (x+dx,y+dy)
        if not(0 <= new[0] < max_x) or not (0 <= new[1] < max_y):
            border += 1
            continue
        if new in pos:
            continue
        if input[new[1]][new[0]] != target:
            border += 1
            continue
        border += get_area_and_border(new[0], new[1], pos)
    return border


def get_data():

    return ""

def part1():

    seen = []
    output = 0

    for x in range(0,len(input[0])):
        for y in range(0,len(input)):
            if (x,y) in seen:
                continue
            pos = []
            border = get_area_and_border(x, y, pos)
            output += len(pos)*border
            print(f"for {input[y][x]}: {len(pos)} * {border} = {len(pos)*border}")
            seen += pos

    print(f"part 1 answer: {output}")
    return output

def is_stile_same_side(xo, yo, xi, yi, pos, dx, dy):
    new_o = (xo + dx, yo + dy)
    new_i = (xi + dx, yi + dy)
    still_out = False
    still_in = False
    if new_o not in pos:
        still_out = True

    if new_i in pos:
        still_in = True

    return still_out and still_in

def find_side_direction(xo,yo,xi,yi,pos):
    for dx, dy in directions:
        if is_stile_same_side(xo, yo, xi, yi, pos, dx, dy):
            return dx,dy
    return 0,0

def find_new_edge(xo, yo,xi,yi,pos,dx,dy):
    if yo - yi == 0: # was up or down   i|o  o|i
        if dy < 0: # was up   i|o  o|i
            if (xi,yi-1) not in pos:
                return xi, yi-1, xi, yi, -1,0 # left
            if (xo,yo-1)  in pos:
                return xo, yo, xo,yo-1, 1,0 # right
        else: # was down
            if (xi,yi+1) not in pos:
                return xi,yi+1, xi,yi, 1,0 # left
            if (xo,yo+1)  in pos:
                return xo, yo, xo, yo+1, -1,0 # right
    elif xo - xi == 0:
        if dx > 0:
            if (xi+1,yi) not in pos:
                return xi+1,yi, xi,yi, 0,-1 # up
            if (xo+1,yo)  in pos:
                return xo, yo, xo+1, yo, 0,1 # down
        else:
            if (xi-1,yi) not in pos:
                return xi-1,yi, xi,yi, 0,1 # down
            if (xo-1,yo)  in pos:
                return xo, yo, xo-1, yo, 0,-1 # up
    assert False




def get_sides(xo,yo,xi,yi,pos):
    start = (xo,yo,xi,yi)
    border_pos = [(xo,yo)]
    sides = 1
    border = 1
    if xo == xi:
        dy = 0
        if yi>yo:
            dx = -1
        else:
            dx = 1
    else:
        dx = 0
        if xi > xo:
            dy = 1
        else:
            dy = -1

    while True:
        assert border<(len(pos)*3)
        while is_stile_same_side(xo, yo, xi, yi, pos, dx, dy):
            xo +=  dx
            xi += dx
            yo += dy
            yi += dy
            if start == (xo,yo,xi,yi):
                sides -= 1
                return sides, border, border_pos
            border_pos.append((xo, yo))
            border += 1
        while not is_stile_same_side(xo, yo, xi, yi, pos, dx, dy):
            xo, yo, xi, yi, dx, dy = find_new_edge(xo, yo, xi, yi, pos, dx, dy)
            if start == (xo, yo, xi, yi):
                return sides, border, border_pos
            sides+=1
            border_pos.append((xo, yo))
            border += 1



def part2():
    seen = []
    output = 0

    for x in range(0, len(input[0])):
        for y in range(0, len(input)):
            if (x, y) in seen:
                continue
            pos = []
            border = get_area_and_border(x, y, pos)
            for dx, dy in directions:
                if (x+dx ,y+dy) not in pos:
                    break
            sides, sides_border , border_pos = get_sides(x+dx ,y+dy,x,y,pos)
            if sides_border != border:
                for xi,yi in pos:
                    found = False
                    for dx, dy in directions:
                        if (xi + dx, yi + dy) not in pos and (xi + dx, yi + dy)  not in border_pos:
                            found = True
                            break
                    if found:
                        sides_new, sides_border_new, border_pos_new = get_sides(xi + dx, yi + dy, xi, yi, pos)
                        sides += sides_new
                        sides_border += sides_border_new
                        border_pos += border_pos_new
                        assert sides_border <= border
                        if sides_border == border:
                            break
            assert sides_border == border


            output += len(pos) * sides
            print(f"for {input[y][x]}: {len(pos)} * {sides} = {len(pos) * sides}")
            seen += pos

    print(f"part 2 answer: {output}")
    return output

def nsides(region):
    total = 0
    for dir in Vec2(0, 0).adj():
        edge_uf = UnionFind(pos for pos in region if pos + dir not in region)
        for pos in edge_uf.elements():
            if (adj := pos + dir.rotate(True)) in edge_uf:
                edge_uf.merge(pos, adj)
            if (adj := pos + dir.rotate(False)) in edge_uf:
                edge_uf.merge(pos, adj)
        total += len(edge_uf)
    return total

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

