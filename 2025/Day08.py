import copy
import json
import re
import heapq
import sys
import timeit
import uuid
from tokenize import group

import sympy as sp
import aoc_lube
import collections
import functools
import math
from aoc_lube import utils

input = """162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689""".splitlines()

aoc_year = 2025
aoc_day = 8
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    boxes = []
    for line in input:
        boxes.append(tuple(map(int,line.split(","))))

    return boxes

def get_distense(box1,box2):
    return math.sqrt((box1[0]-box2[0])**2+(box1[1]-box2[1])**2+(box1[2]-box2[2])**2)


def part1():

    boxes = get_data()
    connections = []
    connected = set()
    queue = []

    distense = dict()
    for box1 in boxes:
        for box2 in boxes:
            if box1 == box2: continue
            if (box1,box2) in distense: continue
            distense[(box1,box2)] = get_distense(box1,box2)
            distense[(box2,box1)] = distense[(box1,box2)]
            heapq.heappush(queue, (distense[(box1,box2)],box1,box2))

    i = 0
    while i < 1000 :
        distense, box1, box2 = heapq.heappop(queue)
        box1_index = -1
        box2_index = -1
        box1_found = False
        box2_found = False
        if not box1 in connected: box1_found = True
        if not box2 in connected: box2_found = True
        for j in range(len(connections)):
            if not box1_found and box1 in connections[j] :
                box1_index = j
                box1_found = True
            if not box2_found and box2 in connections[j] :
                box2_index = j
                box2_found = True
            if box1_found and box2_found: break

        i += 1

        if box1_index != -1 and box1_index == box2_index: continue

        connected.add(box1)
        connected.add(box2)
        if box1_index != -1 and box2_index != -1:
            group = connections[box2_index]
            for box in group: connections[box1_index].add(box)
            connections.remove(group)
        elif box1_index == -1 and box2_index == -1: connections.append(set([box1,box2]))
        elif box1_index == -1 and box2_index != -1: connections[box2_index].add(box1)
        elif box1_index != -1 and box2_index == -1: connections[box1_index].add(box2)

    sizes = [len(group) for group in connections]
    sizes.sort()
    output = sizes[-1]*sizes[-2] * sizes[-3]

    print(f"part 1 answer: {output}")
    return output




def part2():
    boxes = get_data()
    connections = []
    connected = set()

    queue = []

    distense = dict()
    boxes_len = len(boxes)
    for box1 in boxes:
        for box2 in boxes:
            if box1 == box2: continue
            if (box1,box2) in distense: continue
            distense[(box1,box2)] = get_distense(box1,box2)
            distense[(box2,box1)] = distense[(box1,box2)]
            heapq.heappush(queue, (distense[(box1,box2)],box1,box2))

    while len(queue) > 0 :
        distense, box1, box2 = heapq.heappop(queue)
        box1_index = -1
        box2_index = -1
        box1_found = False
        box2_found = False
        if not box1 in connected: box1_found = True
        if not box2 in connected: box2_found = True
        for j in range(len(connections)):
            if not box1_found and box1 in connections[j] :
                box1_index = j
                box1_found = True
            if not box2_found and box2 in connections[j] :
                box2_index = j
                box2_found = True
            if box1_found and box2_found: break

        if box1_index != -1 and box1_index == box2_index: continue

        connected.add(box1)
        connected.add(box2)
        if box1_index != -1 and box2_index != -1:
            group = connections[box2_index]
            for box in group: connections[box1_index].add(box)
            connections.remove(group)
        elif box1_index == -1 and box2_index == -1: connections.append(set([box1,box2]))
        elif box1_index == -1 and box2_index != -1: connections[box2_index].add(box1)
        elif box1_index != -1 and box2_index == -1: connections[box1_index].add(box2)
        if len(connections[0]) == boxes_len: break

    output = box1[0]*box2[0]

    print(f"part 2 answer: {output}")
    return output


def part1_1():
    boxes = get_data()
    # DSU state initialization
    parent = {b: b for b in boxes}
    size = {b: 1 for b in boxes}

    def find(item):
        if parent[item] != item:
            parent[item] = find(parent[item])
        return parent[item]

    def union(item1, item2):
        root1 = find(item1)
        root2 = find(item2)
        if root1 != root2:
            if size[root1] < size[root2]:
                root1, root2 = root2, root1
            parent[root2] = root1
            size[root1] += size[root2]

    queue = []

    distense = dict()
    for box1 in boxes:
        for box2 in boxes:
            if box1 == box2: continue
            if (box1, box2) in distense: continue
            d = get_distense(box1, box2)
            distense[(box1, box2)] = d
            distense[(box2, box1)] = d
            heapq.heappush(queue, (d, box1, box2))

    # Process exactly the 1000 shortest connections
    for _ in range(1000):
        if not queue:
            break
        _, box1, box2 = heapq.heappop(queue)
        union(box1, box2)
        # Even if they are already connected (union does nothing),
        # we still consume one step of the loop.

    # Collect sizes of all distinct circuits
    circuit_sizes = []
    seen_roots = set()
    for box in boxes:
        root = find(box)
        if root not in seen_roots:
            circuit_sizes.append(size[root])
            seen_roots.add(root)

    circuit_sizes.sort(reverse=True)

    # Multiply the 3 largest
    if len(circuit_sizes) >= 3:
        output = circuit_sizes[0] * circuit_sizes[1] * circuit_sizes[2]
    else:
        output = 0  # Handle edge case if fewer than 3 circuits exist

    print(f"part 1 answer: {output}")
    return output


def part2_1():
    boxes = get_data()
    # DSU state initialization
    parent = {b: b for b in boxes}
    size = {b: 1 for b in boxes}
    boxes_len = len(boxes)

    def find(item):
        if parent[item] != item:
            parent[item] = find(parent[item])
        return parent[item]

    def union(item1, item2):
        root1 = find(item1)
        root2 = find(item2)
        if root1 != root2:
            if size[root1] < size[root2]:
                root1, root2 = root2, root1
            parent[root2] = root1
            size[root1] += size[root2]
        return size[root1]

    queue = []

    distense = dict()
    for box1 in boxes:
        for box2 in boxes:
            if box1 == box2: continue
            if (box1, box2) in distense: continue
            d = get_distense(box1, box2)
            distense[(box1, box2)] = d
            distense[(box2, box1)] = d
            heapq.heappush(queue, (d, box1, box2))

    # Process exactly the 1000 shortest connections
    while queue:
        _, box1, box2 = heapq.heappop(queue)
        if union(box1, box2) == boxes_len: break


    output = box1[0]*box2[0]

    print(f"part 2 answer: {output}")
    return output

timer = timeit.Timer(lambda: part1())
elapsed = timer.timeit(1)
print(f'Time taken: {elapsed:.6f} seconds')

timer = timeit.Timer(lambda: part1_1())
elapsed = timer.timeit(1)
print(f'Time taken: {elapsed:.6f} seconds')

timer = timeit.Timer(lambda: part2())
elapsed = timer.timeit(1)
print(f'Time taken: {elapsed:.6f} seconds')
timer = timeit.Timer(lambda: part2_1())
elapsed = timer.timeit(1)
print(f'Time taken: {elapsed:.6f} seconds')

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

