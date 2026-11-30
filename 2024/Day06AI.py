import aoc_lube

# Constants
DIRECTION_UP = (0, -1)


# Function to fetch start data from grid
def get_start_coordinates(grid: list[str]) -> tuple[int, int]:
    for y, line in enumerate(grid):
        if "^" in line:
            return line.find("^"), y
    raise AssertionError("Didn't find start")


# Add two points
def add_points(point: tuple[int, int], direction: tuple[int, int]) -> tuple[int, int]:
    return point[0] + direction[0], point[1] + direction[1]


# Rotate direction by 90 degrees
def rotate_90(direction: tuple[int, int]) -> tuple[int, int]:
    return {
        (0, -1): (1, 0),
        (1, 0): (0, 1),
        (0, 1): (-1, 0),
        (-1, 0): (0, -1)
    }.get(direction, (0, 0))


# Check if position is off the grid
def is_off_grid(position: tuple[int, int], grid: list[str]) -> bool:
    x, y = position
    return not (0 <= x < len(grid[0])) or not (0 <= y < len(grid))


# Check if position is blocked
def is_blocked(position: tuple[int, int], grid: list[str]) -> bool:
    return grid[position[1]][position[0]] == "#" if not is_off_grid(position, grid) else False


# Navigate and find points covered
def navigate_grid(start: tuple[int, int], grid: list[str]) -> set:
    current = start
    direction = DIRECTION_UP
    points = set()

    while not is_off_grid(current, grid):
        points.add(current)
        next_position = add_points(current, direction)
        while is_blocked(next_position, grid):
            direction = rotate_90(direction)
            next_position = add_points(current, direction)
        current = next_position

    return points


def part1() -> int:
    start = get_start_coordinates(grid_input)
    points_covered = navigate_grid(start, grid_input)
    print(f"part 1 answer: {len(points_covered)}")
    return len(points_covered)


def has_loop(start: tuple[int, int], grid: list[str]) -> bool:
    direction = DIRECTION_UP
    points = set()
    current = start

    while not is_off_grid(current, grid):
        points.add((current, direction))
        next_position = add_points(current, direction)
        while is_blocked(next_position, grid):
            direction = rotate_90(direction)
            next_position = add_points(current, direction)
        if (next_position, direction) in points:
            return True
        current = next_position

    return False


def part2() -> int:
    start = get_start_coordinates(grid_input)
    points_covered = navigate_grid(start, grid_input)
    output = 0

    for x, y in points_covered:
        if grid_input[y][x] == ".":
            temp_grid = grid_input.copy()
            temp_grid[y] = temp_grid[y][:x] + "#" + temp_grid[y][x + 1:]
            if has_loop(start, temp_grid):
                output += 1

    print(f"part 2 answer: {output}")
    return output


aoc_year = 2024
aoc_day = 6
grid_input = aoc_lube.fetch(aoc_year, aoc_day).splitlines()
aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
