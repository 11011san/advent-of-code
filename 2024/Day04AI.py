import aoc_lube

aoc_year = 2024
aoc_day = 4
input_data = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def count_xmas_in_grid(grid, word):
    rows, cols = len(grid), len(grid[0])
    word_length = len(word)
    count = 0
    directions = [
        (0, 1),  # Right
        (1, 0),  # Down
        (1, 1),  # Diagonal Down Right
        (1, -1)  # Diagonal Down Left
    ]

    for r in range(rows):
        for c in range(cols):
            for dr, dc in directions:
                if all(
                        0 <= r + dr * i < rows and
                        0 <= c + dc * i < cols and
                        grid[r + dr * i][c + dc * i] == word[i]
                        for i in range(word_length)
                ):
                    count += 1
                    print(f"Found {word} at ({r}, {c}) in direction ({dr}, {dc})")
    return count


def count_x_mas_patterns(grid):
    rows, cols = len(grid), len(grid[0])
    patterns_count = 0

    check_patterns = [
        # Define patterns for "M A S"
        [(0, 0), (1, 1), (2, 0), (2, 0), (2, 2)],  # Diagonally down-right forward
        [(0, 2), (1, 1), (2, 2), (0, 0), (2, 0)],  # Diagonally down-right backward
        [(0, 2), (1, 1), (2, 2), (0, 0), (2, 0)],  # Diagonally down-left backward
        [(0, 0), (1, -1), (2, 0), (2, -2), (0, 0)],  # Diagonally down-left forward
    ]

    for r in range(rows - 2):
        for c in range(2, cols - 2):
            for pattern in check_patterns:
                if all(
                        0 <= r + dr < rows and
                        0 <= c + dc < cols and
                        grid[r + dr][c + dc] == "MAS"[i % 3]
                        for i, (dr, dc) in enumerate(pattern)
                ):
                    patterns_count += 1
                    print(f"Found X-MAS pattern at center ({r + 1}, {c + 1})")

    return patterns_count


def get_data():
    return [list(line) for line in input_data]


def part1():
    grid = get_data()
    output = count_xmas_in_grid(grid, "XMAS")
    print(f"part 1 answer: {output}")
    return output


def part2():
    grid = get_data()
    output = count_x_mas_patterns(grid)
    print(f"part 2 answer: {output}")
    return output


part1()
part2()
# Assume aoc_lube.submit setup exists
aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
