import aoc_lube
import math
import re

aoc_year = 2023
aoc_day = 4
raw_input = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return [line + '\n' for line in raw_input.splitlines()]


def part1():
    input = get_data()
    output = 0
    for row in input:
        card = re.findall('Card\\s+(\\d+):', row)
        num = re.findall('(\\d+)', row.split(':')[1])
        seen = set()
        dupes = [x for x in num if x in seen or seen.add(x)]
        points = math.floor(math.pow(2, len(dupes)) / 2)
        print(f'card {card} there are {len(dupes)} wins, points {points}')
        output += points
    output_value = output
    print(f'part 1 answer: {output_value}')
    return output_value


def part2():
    input = get_data()
    cards = []
    for row in input:
        card = re.findall('Card\\s+(\\d+):', row)
        num = re.findall('(\\d+)', row.split(':')[1])
        seen = set()
        dupes = [x for x in num if x in seen or seen.add(x)]
        cards.append(len(dupes))
    card_dupes = [1] * len(cards)
    for index, num in enumerate(cards):
        if num != 0:
            for x in range(index + 1, index + num + 1):
                card_dupes[x] += card_dupes[index]
    output_value = sum(card_dupes)
    print(f'part 2 answer: {output_value}')
    return output_value


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
