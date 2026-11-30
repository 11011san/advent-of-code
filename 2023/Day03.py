import aoc_lube
import io
import re

aoc_year = 2023
aoc_day = 3
raw_input = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return io.StringIO(raw_input, newline=None).readlines()


def part1():
    input = get_data()
    output = 0
    for index, row in enumerate(input):
        found = re.finditer('(\\d+)', row)
        for number in found:
            done = False
            for i in range(index - 1, index + 2):
                if i == -1 or i == len(input):
                    continue
                for j in range(number.start(1) - 1, number.end(1) + 1):
                    if j == -1 or j == len(row):
                        continue
                    test = input[i][j]
                    symbol = re.findall('([^\\d.\\s])', test)
                    if symbol:
                        output += int(number.group())
                        done = True
                        break
                if done:
                    break
    output_value = output
    print(f'part 1 answer: {output_value}')
    return output_value


def part2():
    input = get_data()

    def part(index):
        if index == 0:
            return input[0:1]
        if index == len(input):
            return input[-2:-1]
        return input[index - 1:index + 2]
    output = 0
    for index, row in enumerate(input):
        found = re.finditer('(\\*)', row)
        for symbol in found:
            symbol_start = symbol.start(1)
            symbol_end = symbol.end(1)
            done = False
            first = 0
            for line in part(index):
                for number in re.finditer('(\\d+)', line):
                    number_start = number.start(1)
                    number_end = number.end(1)
                    if symbol_start <= number_start <= symbol_end or symbol_start <= number_end <= symbol_end or (number_start < symbol_start and number_end > symbol_end):
                        if first == 0:
                            first = int(number.group())
                        else:
                            print(f'line {index + 1} on row {symbol_end}, {first}*{number.group()}')
                            output += first * int(number.group())
                            done = True
                            break
                if done:
                    break
    output_value = output
    print(f'part 2 answer: {output_value}')
    return output_value


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
