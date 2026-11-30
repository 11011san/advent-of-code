import heapq
import sys

import aoc_lube
import networkx as nx
from aoc_lube import utils
from networkx.algorithms.shortest_paths.generic import shortest_path_length

# from networkx.algorithms.threshold import shortest_path_length

input = """#################
#...#...#...#..E#
#.#.#.#.#.#.#.#.#
#.#.#.#...#...#.#
#.#.#.#.###.#.#.#
#...#.#.#.....#.#
#.#.#.#.#.#####.#
#.#...#.#.#.....#
#.#.#####.#.###.#
#.#.#.......#...#
#.#.###.#####.###
#.#.#...#.....#.#
#.#.#.#####.###.#
#.#.#.........#.#
#.#.#.#########.#
#S#.............#
#################""".splitlines()

aoc_year = 2024
aoc_day = 16
input = aoc_lube.fetch(aoc_year, aoc_day).splitlines()


def get_data():
    start = None
    end = None
    for y in range(len(input)):
        for x in range(len(input[y])):
            if input[y][x] == "S":
                start = utils.Vec2(y, x)
            elif input[y][x] == "E":
                end = utils.Vec2(y, x)
            if start and end:
                return start, end
    assert False

directions = {
    "N": utils.Vec2(-1, 0),
    "E": utils.Vec2(0, 1),
    "S": utils.Vec2(1, 0),
    "W": utils.Vec2(0, -1)}
directions_name = dict((v, k) for k, v in directions.items())


def get_length(start, end):
    G = build_graph(end)

    return shortest_path_length(G, (start.y, start.x, "E"), (end.y, end.x, "G"), "weight")


def get_tiles(start, end):
    G = build_graph(end)
    paths = nx.all_shortest_paths(G, source=(start.y, start.x, "E"), target=(end.y, end.x, "G"), weight='weight')
    tiles = set()
    for path in paths:
        for tile in path:
            tiles.add((tile[0], tile[1]))

    # draw_grid(tiles)

    return len(tiles)


def draw_grid(tiles):
    grid = [[char for char in row] for row in input]
    for tile in tiles:
        grid[tile[0]][tile[1]] = f"O"
    grid = "\n".join("".join(x for x in row) for row in grid)
    print(grid)


def build_graph(end):
    G = nx.DiGraph()
    for y in range(len(input)):
        for x in range(len(input[y])):
            if input[y][x] == "#":
                continue
            G.add_edge((y, x, "S"), (y, x, "E"), weight=1000)
            G.add_edge((y, x, "S"), (y, x, "W"), weight=1000)
            G.add_edge((y, x, "N"), (y, x, "E"), weight=1000)
            G.add_edge((y, x, "N"), (y, x, "W"), weight=1000)
            G.add_edge((y, x, "E"), (y, x, "S"), weight=1000)
            G.add_edge((y, x, "E"), (y, x, "N"), weight=1000)
            G.add_edge((y, x, "W"), (y, x, "S"), weight=1000)
            G.add_edge((y, x, "W"), (y, x, "N"), weight=1000)
            for d in ["N", "E", "S", "W"]:
                if input[y + directions[d].y][x + directions[d].x] == "#":
                    continue
                G.add_edge((y, x, d), (y + directions[d].y, x + directions[d].x, d), weight=1)
    # end gold node to account from any direction
    G.add_edge((end.y, end.x, "W"), (end.y, end.x, "G"), weight=0)
    G.add_edge((end.y, end.x, "E"), (end.y, end.x, "G"), weight=0)
    G.add_edge((end.y, end.x, "S"), (end.y, end.x, "G"), weight=0)
    G.add_edge((end.y, end.x, "N"), (end.y, end.x, "G"), weight=0)
    return G



def part1():
    start, end = get_data()

    output = get_length(start, end)

    print(f"part 1 answer: {output}")
    return output


def part2():
    start, end = get_data()

    output = get_tiles(start, end)

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
