import aoc_lube
import networkx as nx
from aoc_lube import utils

input = """###############
#...#...#.....#
#.#.#.#.#.###.#
#S#...#.#.#...#
#######.#.#.###
#######.#.#...#
#######.#.###.#
###..E#...#...#
###.#######.###
#...###...#...#
#.#####.#.###.#
#.#...#.#.#...#
#.#.#.#.#.#.###
#...#...#...###
###############"""

aoc_year = 2024
aoc_day = 20
input = aoc_lube.fetch(aoc_year,aoc_day)

def get_data():

    start = None
    end = None
    grid = input.splitlines()
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "S":
                start = utils.Vec2(y, x)
            elif grid[y][x] == "E":
                end = utils.Vec2(y, x)
            if start and end:
                break
        if start and end:
            break
    maze, G = utils.extract_maze(input)
    path = nx.shortest_path(G,(start.y,start.x),(end.y,end.x))
    return path

def add_shorcut(shortcuts, pont1, pont2):
    if pont1 not in shortcuts:
        shortcuts[pont1] = set()
    shortcuts[pont1].add(pont2)
    if pont2 not in shortcuts:
        shortcuts[pont2] = set()
    shortcuts[pont2].add(pont1)

def find_number_of_shortcuts(path,cut,min_length=100):
    path_map = dict(zip(path, range(len(path))))
    n = neighbors_withing(cut)
    output = 0
    shortcuts = {}
    shortcuts_length = {}
    for i, (y, x) in enumerate(path):
        for d in n:
            if (y + d.y, x + d.x) not in path_map:
                continue
            if (y, x) in shortcuts:
                if (y + d.y, x + d.x) in shortcuts[(y, x)]:
                    continue
            add_shorcut(shortcuts, (y, x), (y + d.y, x + d.x))
            length_test = abs(path_map[(y + d.y, x + d.x)] - i) - diff(utils.Vec2(y + d.y, x + d.x), utils.Vec2(y, x))
            if length_test >= min_length:
                if length_test not in shortcuts_length:
                    shortcuts_length[length_test] = 0
                shortcuts_length[length_test] += 1
                output += 1
    return output, shortcuts_length

def neighbors_withing(d):
    points = set()
    for i in range((d+1)):
        for j in range((d+1)):
            if 2 <= i+j <= d:
                points.add(utils.Vec2(i,j))
                points.add(utils.Vec2(i*-1,j))
                points.add(utils.Vec2(i*-1,j*-1))
                points.add(utils.Vec2(i,j*-1))
    return points

def diff(a,b):
    return abs(a.x-b.x)+abs(a.y-b.y)

def part1():

    path = get_data()
    output, shortcuts_length = find_number_of_shortcuts(path,2,100)

    print(shortcuts_length)
    print(f"part 1 answer: {output}")
    return output


def part2():

    path = get_data()
    output, shortcuts_length = find_number_of_shortcuts(path,20,100)

    print(shortcuts_length)
    print(f"part 2 answer: {output}")
    return output

import time
start_time = time.time()
part1()
part2()
print(f"--- {(time.time() - start_time):.3f} seconds ---")

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,False)

