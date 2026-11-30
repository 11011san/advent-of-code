import aoc_lube

aoc_year = 2023
aoc_day = 14
raw_data = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return [list(row) for row in raw_data.splitlines()]


def tilt(grid, dx, dy):
    height, width = len(grid), len(grid[0])
    ys = range(height - 1, -1, -1) if dy > 0 else range(height)
    xs = range(width - 1, -1, -1) if dx > 0 else range(width)
    for y in ys:
        for x in xs:
            if grid[y][x] != 'O':
                continue
            nx, ny = x, y
            while 0 <= nx + dx < width and 0 <= ny + dy < height and grid[ny + dy][nx + dx] == '.':
                nx += dx
                ny += dy
            grid[y][x], grid[ny][nx] = '.', 'O'


def score(grid):
    return sum((len(grid) - y) * row.count('O') for y, row in enumerate(grid))


def part1():
    grid = get_data()
    tilt(grid, 0, -1)
    return score(grid)


def part2():
    grid = get_data()
    seen = {tuple(''.join(row) for row in grid): (0,)}
    for time in range(1, 1000000000 + 1):
        for dx, dy in ((0, -1), (-1, 0), (0, 1), (1, 0)):
            tilt(grid, dx, dy)
        state = tuple(''.join(row) for row in grid)
        if state in seen:
            offset = (1000000000 - ((1000000000 - time) // (time - seen[state])) * (time - seen[state])) % time
            result = next((key for key, value in seen.items() if value == seen[state] + offset), "key doesn't exist")
            return score(result)
        seen[state] = time


if __name__ == "__main__":
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)