import aoc_lube

#example data
input = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82""".splitlines()

aoc_year = 2025
aoc_day = 1
input = aoc_lube.fetch(aoc_year, aoc_day).splitlines()

def get_data():
    code = []
    for line in input:
        if line[0] == "R":
            code.append(int(line[1:]))
        else:
            code.append(-1*int(line[1:]))
    return code


def part1():
    code = get_data()

    position = 50
    size = 100
    counter = 0

    for move in code:
        position += move
        position %= size
        if position == 0:
            counter += 1


    print(f"part 1 answer: {counter}")
    return counter


def part2():
    code = get_data()

    position = 50
    size = 100
    counter = 0
    left_zero = False

    for move in code:
        counter += abs(move) // size
        remaining_steps = abs(move) % size if move > 0 else -1 * (abs(move) % size)
        position += remaining_steps
        if left_zero == False and ( position > size or position < 0):
            counter += 1
        position %= size
        left_zero = position == 0
        if position == 0:
            counter += 1


    print(f"part 2 answer: {counter}")
    return counter

aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
