import aoc_lube
import collections
import functools
import math
import re

aoc_year = 2023
aoc_day = 8
raw_input = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    input = [line + '\n' for line in raw_input.splitlines()]
    steps = input[0].replace('\n', '')
    nodes = {}
    for line in input[2:]:
        found = re.match('(\\w{3}) = \\((\\w{3}), (\\w{3})\\)$', line)
        if len(found.groups()) == 3:
            nodes[str(found.group(1))] = {'L': str(found.group(2)), 'R': str(found.group(3))}
    return steps, nodes


def part1():
    steps, nodes = get_data()
    print(nodes)
    output = 0
    location = 'AAA'
    while True:
        for step in steps:
            location = nodes[location][step]
            output += 1
            if location == 'ZZZ':
                break
        if location == 'ZZZ':
            break
    output_value = output
    print(f'part 1 answer: {output_value}')
    return output_value


def part2():
    steps, nodes = get_data()
    print(nodes)
    output = 0
    locations = []
    for node in nodes.keys():
        if node.endswith('A'):
            locations.append(node)
    print(f'found start locations {len(locations)} they are {locations}')

    def found_end():
        nonlocal locations
        for location in locations:
            if not location.endswith('Z'):
                return False
        return True
    found = False
    while True:
        for step in steps:
            for index, location in enumerate(locations):
                locations[index] = nodes[location][step]
            output += 1
            if found_end():
                found = True
                break
            if output % 1000 == 0:
                print(output)
        if found:
            break
    output_value = output
    print(f'part 2 answer: {output_value}')
    return output_value


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
