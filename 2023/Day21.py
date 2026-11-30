import aoc_lube

aoc_year = 2023
aoc_day = 21
input = aoc_lube.fetch(aoc_year, aoc_day).strip().split("\n")


def get_data():
    grid = list(input)
    starts = [(x, y, 0) for y, row in enumerate(grid)
              for x, char in enumerate(row) if char == "S"]
    return grid, starts


def part1():
    input, L = get_data()
    steps = 64
    output, seen = set(), set()

    def add_step(x, y, s):
        if (x, y) in seen:
            return
        if input[y][x] != "#":
            seen.add((x, y))
            L.append((x, y, s))

    while L:
        x, y, s = L.pop(0)
        if s == steps:
            output.add((x, y))
            continue
        if s % 2 == 0:
            output.add((x, y))
        s += 1
        add_step(x + 1, y, s)
        add_step(x - 1, y, s)
        add_step(x, y - 1, s)
        add_step(x, y + 1, s)
    return len(output)


def part2():
    input, L = get_data()
    steps = 26501365
    lenX, lenY = len(input[0]), len(input)
    grid_size = 3
    D = {}

    def add_step(x, y, s):
        if input[y % lenY][x % lenX] != "#":
            L.append((x, y, s))

    while L:
        x, y, s = L.pop(0)
        if (x, y) in D:
            continue
        if abs(x // lenX) > grid_size or abs(y // lenY) > grid_size:
            continue
        D[(x, y)] = s
        if s == steps:
            continue
        s += 1
        add_step(x + 1, y, s)
        add_step(x - 1, y, s)
        add_step(x, y - 1, s)
        add_step(x, y + 1, s)

    mem = {}

    def solve(s, edge):
        multiplyer = (steps - s) // lenX
        if (s, edge) in mem:
            return mem[(s, edge)]
        result = 0
        for x in range(1, multiplyer + 1):
            if s + lenX * x <= steps and (s + lenX * x) % 2 == steps % 2:
                result += (x + 1) if not edge else 1
        mem[(s, edge)] = result
        return result

    output = 0
    for point in D:
        s = D[point]
        x, y = point
        if s % 2 == steps % 2 and s <= steps:
            output += 1
        if abs(x // lenX) == grid_size and abs(y // lenY) == grid_size:
            output += solve(s, False)
        elif abs(x // lenX) == grid_size or abs(y // lenY) == grid_size:
            output += solve(s, True)
    return output


if __name__ == "__main__":
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)