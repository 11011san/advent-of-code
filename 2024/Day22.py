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

input = """1
2
3
2024""".splitlines()

aoc_year = 2024
aoc_day = 22
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    return [int(line) for line in input]

def mix_prune(A,B):
    return (A^B)%16777216

def next_secret(A):
    A = mix_prune(A,A*64)
    A = mix_prune(A,A//32)
    return mix_prune(A,A*2048)

def part1():

    inits = get_data()

    output = 0

    for init in inits:
        A = init
        for i in range(2000):
            A = next_secret(A)
        print(f"{init}: {A}")
        output += A

    print(f"part 1 answer: {output}")
    return output

def part2():
    inits = get_data()
    secets_book = {}
    for init in inits:
        A = init
        costs = [int(str(A)[-1:])]
        diffs = [-10]
        for i in range(1,2001):
            A = next_secret(A)
            costs.append(int(str(A)[-1:]))
            diffs.append(costs[i]-costs[i-1])
        secets_book[init] = {"cost":costs,"diff":diffs,"diff_str": ",".join([str(i) if i<0 else "0"+str(i) for i in diffs])}

    max_bananas = 0
    max_banana_seq = []
    seen = set()
    for init, data in secets_book.items():
        costs = data["cost"]
        diffs = data["diff"]
        last_i = 3
        while True:
            try:
                i = costs.index(9,last_i)
            except:
                break
            last_i = i+1
            seq = diffs[i-3:i+1]
            seq_str = ",".join([str(i) if i<0 else "0"+str(i) for i in seq])
            if seq_str in seen:
                continue
            seen.add(seq_str)
            got_banana = 0
            for init_check, data_check in secets_book.items():
                try:
                    i = data_check["diff_str"].index(seq_str)
                    got_banana += data_check["cost"][(i+10)//3]
                except:
                    pass
            if got_banana > max_bananas:
                max_bananas = got_banana
                max_banana_seq = seq_str

    output = max_bananas

    print(f"part 2 answer: {output}, {max_banana_seq}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

