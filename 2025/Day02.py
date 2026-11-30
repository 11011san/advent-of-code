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

input = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124".split(",")

aoc_year = 2025
aoc_day = 2
input = aoc_lube.fetch(aoc_year,aoc_day).split(",")

def get_data():
    list = []
    for line in input:
        list.append(tuple(map(int,line.split("-"))))
    return list

def part1():

    list = get_data()
    output = 0

    for line in list:
        start, end = line
        for i in range(start,end+1):
            text = str(i)
            length = len(text)
            if length % 2 != 0:
                continue
            if text[0:length//2] == text[length//2:]:
                output += i

    print(f"part 1 answer: {output}")
    return output

def getDivisables(num):
    for i in range(1,num//2+1):
        if num % i == 0:
            yield i

def part2():

    list = get_data()
    output = 0

    for line in list:
        start, end = line
        for i in range(start,end+1):
            text = str(i)
            length = len(text)
            for j in getDivisables(length):
                pattern = text[0:j]
                matches = True
                for k in range(j,length,j):
                    if text[k:k+j] != pattern:
                        matches = False
                        break
                if matches:
                    output += i
                    break


    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

