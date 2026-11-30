import aoc_lube
import re

aoc_year = 2023
aoc_day = 11
raw_input = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    input = raw_input.replace('\r\n', '\n').replace('\r', '\n').strip().split('\n')
    stars = []
    start_width = [0] * len(input[0])
    start_height = [0] * len(input)
    for y, row in enumerate(input):
        for star in re.finditer('(#)', row):
            stars.append([star.start(1), y])
            start_width[star.start(1)] += 1
            start_height[y] += 1
    return stars, start_width, start_height


def part1():
    stars, start_width, start_height = get_data()
    x = 0
    y = 1
    for i in range(len(start_width) - 1, -1, -1):
        if start_width[i] == 0:
            for star in stars:
                if star[x] > i:
                    star[x] += 1
    for i in range(len(start_height) - 1, -1, -1):
        if start_height[i] == 0:
            for star in stars:
                if star[y] > i:
                    star[y] += 1
    output = 0
    for i, star1 in enumerate(stars):
        for star2 in stars[i:]:
            output += abs(star1[x] - star2[x]) + abs(star1[y] - star2[y])
    output_value = output
    print(f'part 1 answer: {output_value}')
    return output_value


def part2():
    stars, start_width, start_height = get_data()
    x = 0
    y = 1
    expand = 10 ** 6 - 1
    for i in range(len(start_width) - 1, -1, -1):
        if start_width[i] == 0:
            for star in stars:
                if star[x] > i:
                    star[x] += 1 * expand
    for i in range(len(start_height) - 1, -1, -1):
        if start_height[i] == 0:
            for star in stars:
                if star[y] > i:
                    star[y] += 1 * expand
    output = 0
    for i, star1 in enumerate(stars):
        for star2 in stars[i:]:
            output += abs(star1[x] - star2[x]) + abs(star1[y] - star2[y])
    output_value = output
    print(f'part 2 answer: {output_value}')
    return output_value


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
