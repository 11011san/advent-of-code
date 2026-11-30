import aoc_lube
import re

aoc_year = 2023
aoc_day = 2
raw_input = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return [line + '\n' for line in raw_input.splitlines()]


def part1():
    input = get_data()
    result = 0
    for a in input:
        game = int(re.search('Game (\\d+):', a).group(1))
        red = re.findall('(\\d+) red', a)
        green = re.findall('(\\d+) green', a)
        blue = re.findall('(\\d+) blue', a)
        b = False
        if len([*filter(lambda x: int(x) > 12, red)]) == 0 and len([*filter(lambda x: int(x) > 13, green)]) == 0 and (len([*filter(lambda x: int(x) > 14, blue)]) == 0):
            b = True
            result += game
        print(f'game:{game} pass:{b} red:{red}, green:{green}, blue:{blue}')
    output_value = result
    print(f'part 1 answer: {output_value}')
    return output_value


def part2():
    input = get_data()
    result = 0
    for a in input:
        red = max([int(i) for i in re.findall('(\\d+) red', a)])
        green = max([int(i) for i in re.findall('(\\d+) green', a)])
        blue = max([int(i) for i in re.findall('(\\d+) blue', a)])
        result += red * green * blue
    output_value = result
    print(f'part 2 answer: {output_value}')
    return output_value


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
