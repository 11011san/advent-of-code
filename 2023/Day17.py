import heapq
import aoc_lube

aoc_year = 2023
aoc_day = 17
raw_data = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return raw_data.splitlines()


def solve(ultra):
    grid = get_data()
    initial = ['>', 'v'] if ultra else ['S']
    queue = [(-int(grid[0][0]), 0, 0, d, 0) for d in initial]
    heapq.heapify(queue)
    seen = {}
    moves = {'^': (0, -1), '>': (1, 0), 'v': (0, 1), '<': (-1, 0)}
    while queue:
        score, x, y, direction, straight = heapq.heappop(queue)
        if not (0 <= y < len(grid) and 0 <= x < len(grid[0])):
            continue
        straight += 1
        score += int(grid[y][x])
        if x == len(grid[0]) - 1 and y == len(grid) - 1:
            return score
        key = (x, y, direction, straight)
        if key in seen:
            assert score >= seen[key]
            continue
        seen[key] = score
        if straight < (10 if ultra else 3) and direction in moves:
            dx, dy = moves[direction]
            heapq.heappush(queue, (score, x + dx, y + dy, direction, straight))
        if not ultra or straight >= 4:
            for d, (dx, dy) in moves.items():
                if (d in '^v' and direction in '^v') or (d in '><' and direction in '><'):
                    continue
                heapq.heappush(queue, (score, x + dx, y + dy, d, 0))
    return 0


def part1():
    return solve(False)


def part2():
    return solve(True)


if __name__ == '__main__':
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)