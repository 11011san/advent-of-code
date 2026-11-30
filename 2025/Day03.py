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

input = """987654321111111
811111111111119
234234234234278
818181911112111""".splitlines()

aoc_year = 2025
aoc_day = 3
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    banks = []
    for line in input:
        banks.append([int(x) for x in line])
    return banks

def part1():

    banks = get_data()


    output = 0

    for bank in banks:
        first = bank[0]
        second = bank[1]
        for i in range(1,len(bank)-1):
            if bank[i] > first:
                first = bank[i]
                second = bank[i+1]
            elif bank[i] > second:
                second = bank[i]

        if bank[-1] > second:
            second = bank[-1]
        output += (first *10) + second

    print(f"part 1 answer: {output}")
    return output

def part2():

    banks = get_data()


    output = 0

    for bank in banks:
        switches = [bank[x] for x in range(12)]
        length = len(bank)
        for i in range(1,len(bank)):
            index = 0 if length-i > 12 else 12-(length-i)
            for j in range(i,i+12 if i+12 < length else length):
                if switches[index] < bank[j]:
                    index2 = 0
                    for k in range(index,12):
                        switches[k] = bank[j+index2]
                        index2 += 1
                index += 1


        output += int(''.join(str(x) for x in switches))

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

