import re
import aoc_lube

# Constants for the year and day of the advent challenge
aoc_year = 2024
aoc_day = 3

# Fetch the input for the specific advent challenge
input_data = aoc_lube.fetch(aoc_year, aoc_day)


def part1():
    # Pattern to match valid mul instructions
    mul_pattern = re.compile(r"mul\((\d+),(\d+)\)")
    muls = mul_pattern.findall(input_data)

    # Calculate the output by multiplying numbers in valid instructions
    output = sum(int(x) * int(y) for x, y in muls)
    print(f"Part 1 answer: {output}")
    return output


def part2():
    # Compile patterns for instructions
    do_pattern = re.compile(r"do\(\)")
    dont_pattern = re.compile(r"don't\(\)")
    mul_pattern = re.compile(r"mul\((\d+),(\d+)\)")

    # Start with multiplication enabled
    enabled = True
    output = 0
    i = 0

    while i < len(input_data):
        if input_data.startswith("do()", i):
            enabled = True
            i += len("do()")
        elif input_data.startswith("don't()", i):
            enabled = False
            i += len("don't()")
        else:
            mul_match = mul_pattern.match(input_data, i)
            if mul_match and enabled:
                x, y = map(int, mul_match.groups())
                output += x * y
                i += len(mul_match.group(0))
            else:
                i += 1

    print(f"Part 2 answer: {output}")
    return output

# Submit the solutions
aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
