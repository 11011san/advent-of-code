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

raw_input = """p=0,4 v=3,-3
p=6,3 v=-1,-3
p=10,3 v=-1,2
p=2,0 v=2,-1
p=0,0 v=1,3
p=3,0 v=-2,-2
p=7,6 v=-1,-3
p=3,0 v=-1,-2
p=9,3 v=2,3
p=7,3 v=-1,2
p=2,4 v=2,-3
p=9,5 v=-3,-3""".splitlines()

aoc_year = 2024
aoc_day = 14
raw_input = aoc_lube.fetch(aoc_year, aoc_day).splitlines()

def get_data():

    robots = []
    for line in raw_input:
        values = list(utils.extract_ints(line))
        robots.append([utils.Vec2(values[1],values[0]),utils.Vec2(values[3],values[2])])
    return robots

def modulaus(a,b):
    return utils.Vec2( a.y % b.y,a.x % b.x)

def part1():

    robots = get_data()
    room = utils.Vec2(103,101)

    for time in range(100):
        step(robots, room)

    output = [0,0,0,0]
    for robot in robots:
        if robot[0].x < room.x//2 and robot[0].y < room.y//2:
            output[0] += 1
        elif robot[0].x < room.x//2 and robot[0].y > room.y/2:
            output[1] += 1
        elif robot[0].x > room.x//2 and robot[0].y < room.y//2:
            output[2] += 1
        elif robot[0].x > room.x//2 and robot[0].y > room.y//2:
            output[3] += 1

    print(f"part 1 answer: {math.prod(output)}")
    return math.prod(output)

def distribution(robots):
    mean = (sum(r[0].x for r in robots)/len(robots),sum(r[0].y for r in robots)/len(robots))
    standard_deviation = (math.sqrt(sum((r[0].x-mean[0])**2 for r in robots)/len(robots)), math.sqrt(sum((r[0].y-mean[1])**2 for r in robots)/len(robots)))
    return standard_deviation , mean


def part2_2():

    robots = get_data()
    room = utils.Vec2(103,101)
    init_standard_deviation, init_mean = distribution(robots)
    i = 0
    period_y =[]
    period_x = []
    while True:
        for robot in robots:
            robot[0] +=(robot[1])
            robot[0] = modulaus(robot[0],room)
        i += 1
        new_standard_deviation, new_mean = distribution(robots)
        if abs(new_standard_deviation[0] - init_standard_deviation[0]) > 5:
            period_x.append(i)
        if abs(new_standard_deviation[1] - init_standard_deviation[1])>5:
            period_y.append(i)
        if len(period_x) >= 2 and len(period_y) >= 2:
            break
        assert i < 7000
    x_period = period_x[1] - period_x[0]
    y_period = period_y[1] - period_y[0]
    output = utils.chinese_remainder_theorem([x_period,y_period],[period_x[0]%x_period,period_y[0]%y_period])

    print(f"part 2 answer: {output}")
    return output


def part2():

    robots = get_data()
    room = utils.Vec2(103,101)
    init_standard_deviation, init_mean = distribution(robots)
    i = 0
    while True:
        step(robots, room)
        i += 1
        new_standard_deviation, new_mean = distribution(robots)
        if abs(new_standard_deviation[0] - init_standard_deviation[0]) > 5 and abs(new_standard_deviation[1] - init_standard_deviation[1])>5:
            # display_image(robots, room)
            break

    output = i
    print(f"part 2 answer: {output}")
    return output


def step(robots, room):
    for robot in robots:
        robot[0] += (robot[1])
        robot[0] = modulaus(robot[0], room)


def display_image(robots, room):
    grid = [[0 for _ in range(room.x)] for _ in range(room.y)]
    for robot in robots:
        grid[robot[0].y][robot[0].x] += 1
        grid[robot[0].y][robot[0].x] %= 9
    grid = "\n".join("".join(str(x) if x > 0 else "." for x in row) for row in grid)
    print(grid)

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2_2,True)

