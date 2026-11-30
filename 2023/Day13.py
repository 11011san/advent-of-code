import aoc_lube

aoc_year = 2023
aoc_day = 13
raw_data = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    patterns = raw_data.strip().split("\n\n")
    return [(rows, [''.join(s) for s in zip(*rows)])
            for rows in (pattern.splitlines() for pattern in patterns)]


def split_pattern(row, split):
    left, right = row[:split], row[split:]
    if len(left) > len(right):
        left = left[len(left) - len(right):]
    else:
        right = right[:len(left)]
    return left, right


def check_pos(rows, positions, smudges):
    for index in positions:
        badness = 0
        for row in rows:
            left, right = split_pattern(row, index)
            badness += sum(a != b for a, b in zip(left[::-1], right))
        if badness == smudges:
            return index
    return 0


def part1():
    output = 0
    for rows, columns in get_data():
        vertical = check_pos(rows, range(1, len(rows[0])), 0)
        horizontal = check_pos(columns, range(1, len(columns[0])), 0) * 100
        output += max(vertical, horizontal)
    return output


def part2():
    output = 0
    for rows, columns in get_data():
        output += check_pos(rows, range(1, len(rows[0])), 1)
        output += 100 * check_pos(columns, range(1, len(columns[0])), 1)
    return output


if __name__ == "__main__":
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)