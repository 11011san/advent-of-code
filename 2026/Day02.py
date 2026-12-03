import aoc_lube
from timing import timed

input = """roygbvroygbvroygbv""".splitlines()

aoc_year = 2026
aoc_day = 2
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

base = list("roygbv")

def get_data():

    return list(input[0])

def count(program):
    steps = 1
    position = 1
    for target in program:
        while True:
            position = (position + 1) % len(base)
            steps += 1
            if target == base[position]:
                break
    return steps

@timed
def part1():

    program = get_data()

    output = count(program)
    print(f"part 1 answer: {output}")
    return output

@timed
def part2():

    program = get_data()

    counts = [0,0,0,0,0,0]

    for target in program:
        counts[base.index(target)] += 1
    new_program = []
    for position in [0,5,4,3,2,1]:
        for _ in range(counts[position]):
            new_program.append(base[position])

    output = count(new_program)
    print(f"part 2 answer: {output}")
    return output

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

