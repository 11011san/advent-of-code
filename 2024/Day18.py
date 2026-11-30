import aoc_lube
import networkx
from aoc_lube import utils
from networkx.algorithms.shortest_paths.generic import shortest_path_length

input = """5,4
4,2
4,5
3,0
2,1
6,3
2,4
1,5
0,6
3,3
2,6
5,1
1,2
5,5
2,5
6,5
1,4
0,4
6,4
1,1
6,1
1,0
0,5
1,6
2,0""".splitlines()
size = 7
drops = 12
aoc_year = 2024
aoc_day = 18
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()
size = 71
drops = 1024

def get_data(fall):

    grid = [["." for _ in range(size)]for _ in range(size)]
    for i, line in enumerate(input):
        if i >= fall:
            break
        x,y = line.split(",")
        grid[int(y)][int(x)] = "#"
    grid = "\n".join("".join(x for x in row) for row in grid)

    return utils.extract_maze(grid)

def part1():

    maze, G = get_data(drops)

    output = shortest_path_length(G, (0, 0), (size - 1, size - 1))

    print(f"part 1 answer: {output}")
    return output

def part2():

    fall = drops
    offset = (len(input) - fall)
    while offset > 0:
        offset //= 2
        maze, G = get_data(fall)
        try:
            shortest_path_length(G, (0, 0), (size - 1, size - 1))
            fall += offset
        except networkx.exception.NetworkXNoPath:
            fall -= offset
        except:
            assert False


    maze, G = get_data(fall)
    try:
        shortest_path_length(G, (0, 0), (size - 1, size - 1))
        output = input[fall]
    except networkx.exception.NetworkXNoPath:
        output = input[fall-1]

    print(f"part 2 answer: {output}")
    return output

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

