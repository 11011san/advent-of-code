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

input = """2333133121414131402"""

aoc_year = 2024
aoc_day = 9
input = aoc_lube.fetch(aoc_year,aoc_day)

def get_data():
    ids = {}
    for i in range(0, len(input)-1, 2):
        ids[int(i/2)] = {"d": int(input[i]), "f": int(input[i + 1])}
    ids[max(ids)+1] = {"d": int(input[len(input)-1]),"f":0}
    return ids

def part1():

    output = 0

    ids = get_data()
    last = max(ids)
    id = 0
    checking = True
    pos = 0
    while checking:
        for j in range(0,ids[id]["d"]):
            output += pos * id
            pos += 1
        free = ids[id]["f"]
        for j in range(0,free):
            if ids[last]["d"] == 0:
                last -= 1
            if last == id:
                checking = False
                break
            output += pos * last
            pos += 1
            ids[last]["d"] -= 1
        id += 1


    print(f"part 1 answer: {output}")
    return output

def part2():

    output = 0

    ids = get_data()
    order = []
    for id in ids:
        file = ids[id]
        file["id"] = id
        order.append(file)

    for file in list(reversed(order)):
        for i, lot in enumerate(order):
            if file == lot:
                break
            if lot["f"] >= file["d"]:
                order[order.index(file)-1]["f"] += file["d"]+ file["f"]
                order.remove(file)
                order.insert(i+1,file)
                file["f"] = lot["f"] - file["d"]
                lot["f"] = 0
                break

    pos = 0
    for file in order:
        output += sum([i * file["id"] for i in range(pos, pos + file["d"])])
        pos += file["d"] + file["f"]

    print(f"part 2 answer: {output}")
    return output

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

