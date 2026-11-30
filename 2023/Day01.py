import aoc_lube
import re

aoc_year = 2023
aoc_day = 1
raw_input = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return [line + '\n' for line in raw_input.splitlines()]


def part1():
    input = get_data()
    output = 0
    for a in input:
        found1 = re.search('^[^\\d]*(\\d)', a)
        found2 = re.search('([\\d])[^\\d]*$', a)
        output += int(str(found1.group(1)) + str(found2.group(1)))
    output_value = output
    print(f'part 1 answer: {output_value}')
    return output_value


def part2():
    input = get_data()

    def convert(value):
        match value:
            case 'one':
                return 1
            case 'two':
                return 2
            case 'three':
                return 3
            case 'four':
                return 4
            case 'five':
                return 5
            case 'six':
                return 6
            case 'seven':
                return 7
            case 'eight':
                return 8
            case 'nine':
                return 9
        return int(value)
    output = 0

    def findLast(param, a):
        for i in range(len(a), -1, -1):
            found1 = re.findall(param, a[0:i])
            if found1:
                return found1[0]
    for a in input:
        found = re.findall('(one|two|three|four|five|six|seven|eight|nine|\\d)', a)
        b = convert(found[0]) * 10 + convert(findLast('(one|two|three|four|five|six|seven|eight|nine|\\d)$', a))
        output += b
    output_value = output
    print(f'part 2 answer: {output_value}')
    return output_value


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
