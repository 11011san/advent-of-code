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

input = """Register A: 2024
Register B: 0
Register C: 0

Program: 0,3,5,4,3,0""".splitlines()

aoc_year = 2024
aoc_day = 17
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    A = list(utils.extract_ints(input[0]))[0]
    B = list(utils.extract_ints(input[1]))[0]
    C = list(utils.extract_ints(input[2]))[0]
    P = list(utils.extract_ints(input[4]))

    return A,B,C,P

def get_combo_operand(A,B,C,P,i):
    if P[i] <= 3:
        return P[i]
    elif P[i] == 4:
        return A
    elif P[i] == 5:
        return B
    elif P[i] == 6:
        return C
    else:
        assert False, "bad operand"

def part1():

    A,B,C,P = get_data()

    output = run(A, B, C, P)
    output = ",".join(str(i) for i in output)
    print(f"part 1 answer: {output}")
    return output


def run(A, B, C, P):
    i = 0
    output = []
    outputted = 0
    while i < len(P):
        outputted += 1
        if P[i] == 0:  # adv
            A = A // (2 ** get_combo_operand(A, B, C, P, i + 1))
            i += 2
        elif P[i] == 1:  # bxl
            B = B ^ P[i + 1]
            i += 2
        elif P[i] == 2:  # bst
            B = get_combo_operand(A, B, C, P, i + 1) % 8
            i += 2
        elif P[i] == 3:  # jnz
            if A == 0:
                i += 2
            else:
                i = P[i + 1]
        elif P[i] == 4:  # bxc
            B = B ^ C
            i += 2
        elif P[i] == 5:  # out
            output.append(get_combo_operand(A, B, C, P, i + 1) % 8)
            outputted = 0
            i += 2
        elif P[i] == 6:  # bdv
            B = A // (2 ** get_combo_operand(A, B, C, P, i + 1))
            i += 2
        elif P[i] == 7:  # cdv
            C = A // (2 ** get_combo_operand(A, B, C, P, i + 1))
            i += 2
        else:
            assert False, "bad instruction"
        if outputted >= 10:
            print("loop lock")
            return None
        if len(output) > len(P):
            print("output to long")
            return None
    return output

def find_A(P,A,B,C,i):
    if i == -1:
        return A
    for j in range(8):
        output = run(A, B, C, P)
        if output[i] == P[i]:
            A_pos = find_A(P,A,B,C,i-1)
            if A_pos:
                return A_pos
        A += 8 ** i
    return None

def part2():
    A, B, C, P = get_data()

    output = find_A(P,8**(len(P)-1),B,C,len(P)-1)

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

