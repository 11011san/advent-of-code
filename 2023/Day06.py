import aoc_lube
import math
import re

aoc_year = 2023
aoc_day = 6
raw_input = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return [line + '\n' for line in raw_input.splitlines()]


def part1():
    input = get_data()
    time = [int(i) for i in re.findall('(\\d+)', input[0])]
    distance = [int(i) for i in re.findall('(\\d+)', input[1])]
    output = 1
    for race in range(0, len(time)):
        wins = 0
        for hold in range(0, time[race]):
            if (time[race] - hold) * hold > distance[race]:
                wins += 1
        output *= wins
    output_value = output
    print(f'part 1 answer: {output_value}')
    return output_value


def part2():
    input = get_data()
    time = int(input[0].split(':')[1].replace(' ', ''))
    distance = int(input[1].split(':')[1].replace(' ', ''))
    wins = 0
    for hold in range(0, time):
        if (time - hold) * hold > distance:
            wins += 1
    output_value = wins
    print(f'part 2 answer: {output_value}')
    return output_value


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
