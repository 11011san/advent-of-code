import aoc_lube

aoc_year = 2023
aoc_day = 16
raw_data = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return raw_data.splitlines()


def energized(x, y, direction, grid=None):
    if grid is None:
        grid = get_data()
    moves = {'N': (0, -1), 'E': (1, 0), 'S': (0, 1), 'W': (-1, 0)}
    mirrors = {'/': {'N': 'E', 'E': 'N', 'S': 'W', 'W': 'S'},
               '\\': {'N': 'W', 'E': 'S', 'S': 'E', 'W': 'N'}}
    seen = set()
    stack = [(x, y, direction)]
    while stack:
        x, y, direction = stack.pop()
        if not (0 <= y < len(grid) and 0 <= x < len(grid[0])) or (x, y, direction) in seen:
            continue
        seen.add((x, y, direction))
        char = grid[y][x]
        if char in mirrors:
            directions = (mirrors[char][direction],)
        elif char == '-' and direction in 'NS':
            directions = ('E', 'W')
        elif char == '|' and direction in 'EW':
            directions = ('N', 'S')
        else:
            directions = (direction,)
        for d in directions:
            dx, dy = moves[d]
            stack.append((x + dx, y + dy, d))
    return len({(x, y) for x, y, _ in seen})


def part1():
    return energized(0, 0, 'E')


def part2():
    grid = get_data()
    height, width = len(grid), len(grid[0])
    return max([energized(x, y, d, grid) for x in range(width)
                for y, d in ((0, 'S'), (height - 1, 'N'))] +
               [energized(x, y, d, grid) for y in range(height)
                for x, d in ((0, 'E'), (width - 1, 'W'))])


if __name__ == '__main__':
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)