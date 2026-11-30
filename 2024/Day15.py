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

input = """##########
#..O..O.O#
#......O.#
#.OO..O.O#
#..O@..O.#
#O#..O...#
#O..O..O.#
#.OO.O.OO#
#....O...#
##########

<vv>^<v^>v>^vv^v>v<>v^v<v<^vv<<<^><<><>>v<vvv<>^v^>^<<<><<v<<<v^vv^v>^
vvv<<^>^v^^><<>>><>^<<><^vv^^<>vvv<>><^^v>^>vv<>v<<<<v<^v>^<^^>>>^<v<v
><>vv>v^v^<>><>>>><^^>vv>v<^^^>>v^v^<^^>v^^>v^<^v>v<>>v^v^<v>v^^<^^vv<
<<v<^>>^^^^>>>v^<>vvv^><v<<<>^^^vv^<vvv>^>v<^^^^v<>^>vvvv><>>v^<<^^^^^
^><^><>>><>^^<<^^v>>><^<v>^<vv>>v>>>^v><>^v><<<<v>>v<v<v>vvv>^<><<>^><
^>><>^v<><^vvv<^^<><v<<<<<><^v<<<><<<^^<v<^^^><^>>^<v^><<<^>>^v<v^v<v^
>^>>^v>vv>^<<^v<>><<><<v<<v><>v<^vv<<<>^^v^>^^>>><<^v>>v^v><^^>>^<>vv^
<><^^>^^^<><vvvvv^v<v<<>^v<v>v<<^><<><<><<<^^<<<^<<>><<><^^^>^^<>^>v<>
^^>vv<^v^v<vv>^<><v<^v>^^^>>>^^vvv^>vvv<>>>^<^>>>>>^<<^v>^vvv<>^<><<v>
v^^>>><<^^<>>^v^<v^vv<>v^<<>^<^v^v><^<<<><<^<v><v<>vv>>v><v^<vv<>v^<<^""".splitlines()

# input = """########
# #..O.O.#
# ##@.O..#
# #...O..#
# #.#.O..#
# #...O..#
# #......#
# ########
#
# <^^>>>vv<v>>v<<""".splitlines()

aoc_year = 2024
aoc_day = 15
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    grid = []
    i = 0
    pos = utils.Vec2(0,0)
    while len(input[i]) > 0:
        grid.append([n for n in input[i]])
        if "@" in input[i]:
            x = input[i].find("@")
            pos = utils.Vec2(i,x)
        i += 1
    moves = []
    while i < len(input):
        moves += [n for n in input[i]]
        i += 1
    return grid, moves, pos

def move_robot(grid, pos, move):
    if move == "<":
        dir = utils.Vec2(0,-1)
    elif move == ">":
        dir = utils.Vec2(0,+1)
    elif move == "^":
        dir = utils.Vec2(-1,0)
    elif move == "v":
        dir = utils.Vec2(+1,0)
    else:
        assert False
    moved = []
    can_move = check_also_move(grid, pos+dir, dir, moved)
    if not can_move:
        return pos
    while moved:
        box = moved.pop()
        if box in moved:
            moved.remove(box)
        new_pos = box + dir
        grid[new_pos.y][new_pos.x] = grid[box.y][box.x]
        grid[box.y][box.x] = "."

    grid[pos.y][pos.x] = "."
    new_pos = pos + dir
    grid[new_pos.y][new_pos.x] = "@"
    return new_pos

def check_also_move(grid, pos, dir, moved):
    to_check = [pos]
    while to_check:
        pos = to_check.pop(0)
        if not pos.inbounds([len(grid),len(grid[0])]):
            assert False
        if grid[pos.y][pos.x] == ".":
            continue
        elif grid[pos.y][pos.x] == "#":
            return False
        elif grid[pos.y][pos.x] == "O":
            moved.append(pos)
            if pos+dir not in to_check:
                to_check.append(pos+dir)
        elif grid[pos.y][pos.x] == "[":
            moved.append(pos)
            moved.append(pos + utils.Vec2(0, 1))
            if dir.y != 0:
                if pos + dir+utils.Vec2(0,1) not in to_check:
                    to_check.append(pos+dir+utils.Vec2(0,1))
                if pos + dir not in to_check:
                    to_check.append(pos+dir)
            else:

                if pos + dir +utils.Vec2(0,1) not in to_check:
                    to_check.append(pos+dir+utils.Vec2(0,1))

        elif grid[pos.y][pos.x] == "]":
            moved.append(pos)
            moved.append(pos + utils.Vec2(0, -1))
            if dir.y != 0:
                if pos + dir + utils.Vec2(0,-1) not in to_check:
                    to_check.append(pos+dir+utils.Vec2(0,-1))
                if pos + dir not in to_check:
                    to_check.append(pos+dir)
            else:
                if pos + dir + utils.Vec2(0,-1) not in to_check:
                    to_check.append(pos+dir+utils.Vec2(0,-1))
        else:
            assert False
    return True

def part1():

    grid, moves, pos = get_data()

    for move in moves:
        pos = move_robot(grid, pos, move)

    output = 0

    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == "O":
                output += 100*y+x

    print(f"part 1 answer: {output}")
    return output

def widen_grid(grid):
    for y in range(len(grid)):
        new = []
        for x in range(len(grid[y])):
            if grid[y][x] == "#":
                new += ["#","#"]
            elif grid[y][x] == "O":
                new += ["[","]"]
            elif grid[y][x] == ".":
                new += [".","."]
            elif grid[y][x] == "@":
                new += ["@","."]
        grid[y] = new
    return grid, find_robot(grid)

def find_robot(grid):
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "@":
                return utils.Vec2(y,x)
    assert False

def part2():

    grid, moves, pos = get_data()
    grid, pos = widen_grid(grid)

    for i, move in enumerate(moves):
        # print(f"on move {i}/{len(moves)}")
        pos = move_robot(grid, pos, move)

    output = 0

    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == "[":
                output += 100*y+x


    print(f"part 2 answer: {output}")
    return output

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

