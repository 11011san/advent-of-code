import aoc_lube

#example data
input = """3   4
4   3
2   5
1   3
3   9
3   3""".splitlines()

aoc_year = 2024
aoc_day = 1
input = aoc_lube.fetch(aoc_year, aoc_day).splitlines()


def get_data():
    left = []
    right = []

    for line in input:
        numbers = line.split("   ")
        left.append(int(numbers[0]))
        right.append(int(numbers[1]))
    return left, right


def part1():
    left, right = get_data()

    left.sort()
    right.sort()

    output = 0

    for i in range(0, len(left)):
        output += abs(left[i] - right[i])

    print(f"part 1 answer: {output}")
    return output


def part2():
    left, right = get_data()

    right_count = {}
    for number in right:
        if number in right_count:
            right_count[number] += 1
        else:
            right_count[number] = 1

    output = 0

    for number in left:
        if number in right_count:
            output += number * right_count[number]

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
