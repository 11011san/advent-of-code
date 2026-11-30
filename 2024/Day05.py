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

input = """47|53
97|13
97|61
97|47
75|29
61|13
75|53
29|13
97|29
53|29
61|53
97|53
61|29
47|13
75|47
97|75
47|61
75|61
47|29
75|13
53|13

75,47,61,53,29
97,61,53,29,13
75,29,13
75,97,47,61,53
61,13,29
97,13,75,29,47""".splitlines()

aoc_year = 2024
aoc_day = 5
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    rules = {}
    lists = []
    doing_rules = True
    for line in input:
        if line == "":
            doing_rules = False
            continue
        if doing_rules:
            parts = list(map(int,line.split("|")))
            if parts[0] not in rules:
                rules[parts[0]] = {}
                rules[parts[0]]["before"]=[]
                rules[parts[0]]["after"]=[]
            if parts[1] not in rules:
                rules[parts[1]] = {}
                rules[parts[1]]["before"]=[]
                rules[parts[1]]["after"]=[]
            rules[parts[0]]["before"].append(parts[1])
            rules[parts[1]]["after"].append(parts[0])
        else:
            lists.append(list(map(int,line.split(","))))

    return rules, lists

def check_order(order,rules):
    for page in range(0, len(order)):
        for check in range(0, len(order)):
            if check == page:
                continue
            elif check < page:
                if order[check] in rules[order[page]]["before"]:
                    return False
            else:
                if order[check] in rules[order[page]]["after"]:
                    return False
    return True

def part1():

    rules, lists = get_data()

    output = 0

    for order in lists:
        if check_order(order,rules):
            output += order[int(len(order)/2)]


    print(f"part 1 answer: {output}")
    return output

def reorder(order, rules):
    for page in range(0, len(order)):
        for check in range(0, len(order)):
            if check == page:
                continue
            elif check < page:
                if order[check] in rules[order[page]]["before"]:
                    order[check], order[page] = order[page], order[check]
                    return order
            else:
                if order[check] in rules[order[page]]["after"]:
                    order[check], order[page] = order[page], order[check]
                    return order
    return order


def part2():

    rules, lists = get_data()

    output = 0

    for order in lists:
        if not check_order(order,rules):
            while not check_order(order,rules):
                order = reorder(order, rules)

            output += order[int(len(order)/2)]


    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

