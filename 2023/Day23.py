import aoc_lube

aoc_year = 2023
aoc_day = 23
input = aoc_lube.fetch(aoc_year, aoc_day).strip().split("\n")


def get_data():
    return [[*x] for x in input]


def part1():
    grid = get_data()
    P, mem = [], {}
    for x, char in enumerate(grid[0]):
        if char == ".":
            P.append((0, x, 0, x, 0))
            break
    lenY, lenX = len(grid), len(grid[0])
    while P:
        assert len(P) < 10, f"to long P {len(P)}, {P}"
        d, x, y, px, py = P.pop()
        if (x, y) in mem and mem[(x, y)] > d:
            continue
        mem[(x, y)] = d
        if grid[y][x] == "<":
            if x - 1 == px and y == py:
                continue
            P.append((d + 1, x - 1, y, x, y))
        elif grid[y][x] == ">":
            if x + 1 == px and y == py:
                continue
            P.append((d + 1, x + 1, y, x, y))
        elif grid[y][x] == "v":
            if x == px and y + 1 == py:
                continue
            P.append((d + 1, x, y + 1, x, y))
        elif grid[y][x] == "^":
            if x == px and y - 1 == py:
                continue
            P.append((d + 1, x, y - 1, x, y))
        else:
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                if x + dx == px and y + dy == py:
                    continue
                if not (0 < x + dx < lenX and 0 <= y + dy < lenY):
                    continue
                if grid[y + dy][x + dx] == "#":
                    continue
                P.append((d + 1, x + dx, y + dy, x, y))
    y = len(grid) - 1
    for x, char in enumerate(grid[y]):
        if char == ".":
            break
    return mem[(x, y)]


def part2():
    grid = get_data()
    P = []
    lenY, lenX = len(grid), len(grid[0])
    for x, char in enumerate(grid[0]):
        if char == ".":
            start = (x, 0)
            break
    for x, char in enumerate(grid[lenY - 1]):
        if char == ".":
            end = (x, lenY - 1)
            break
    P.append((start, -1, start, start))
    N = {}
    while P:
        pos, d, prev, source = P.pop()
        cross = []
        if pos == end:
            if source not in N:
                N[source] = {}
            if pos not in N:
                N[pos] = {}
            N[source][pos] = d
            N[pos][source] = d
            continue
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx, ny = pos[0] + dx, pos[1] + dy
            if not (0 < nx < lenX and 0 <= ny < lenY):
                continue
            if grid[ny][nx] == "#":
                continue
            if (nx, ny) == prev:
                continue
            cross.append((nx, ny))
        if len(cross) == 0:
            continue
        elif len(cross) == 1:
            P.append((cross[0], d + 1, pos, source))
        else:
            if source not in N:
                N[source] = {}
            if pos not in N:
                N[pos] = {}
            N[source][pos] = d
            N[pos][source] = d
            if len(N[pos]) == len(cross) + 1:
                continue
            for next in cross:
                P.append((next, 0, pos, pos))
    P.append((start, 0, []))
    output = 0
    mem = {}
    while P:
        pos, d, path = P.pop()
        if pos == end:
            if output < d:
                output = d
            continue
        for next in N[pos]:
            if next in path:
                continue
            path1 = path.copy()
            path1.append((pos))
            P.append((next, d + N[pos][next] + 1, path1))
    return output


if __name__ == "__main__":
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)