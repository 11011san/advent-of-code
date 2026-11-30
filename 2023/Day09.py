import aoc_lube
import collections
import functools
import math
import re

aoc_year = 2023
aoc_day = 9
raw_input = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return [line + '\n' for line in raw_input.splitlines()]


def part1():
    input = get_data()
    output = 0
    for row in input:
        part = list(map(lambda x: int(x), row.split(' ')))
        diffs = [part]
        for level_index in range(0, len(part)):
            level = []
            for i in range(1, len(diffs[level_index])):
                level.append(diffs[level_index][i] - diffs[level_index][i - 1])
            diffs.append(level)
            if not any((x != 0 for x in level)):
                break
        add = 0
        for level_index in range(len(diffs) - 2, -1, -1):
            add = diffs[level_index][-1] + add
        output += add
    output_value = output
    print(f'part 1 answer: {output_value}')
    return output_value


def part2():
    input = get_data()
    output = 0
    for row in input:
        part = list(map(lambda x: int(x), row.split(' ')))
        diffs = [part]
        for level_index in range(0, len(part)):
            level = []
            for i in range(1, len(diffs[level_index])):
                level.append(diffs[level_index][i] - diffs[level_index][i - 1])
            diffs.append(level)
            if not any((x != 0 for x in level)):
                break
        add = 0
        for level_index in range(len(diffs) - 2, -1, -1):
            add = diffs[level_index][0] - add
        output += add
    output_value = output
    print(f'part 2 answer: {output_value}')
    return output_value


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
