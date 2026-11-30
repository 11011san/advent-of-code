import aoc_lube

from aoc_lube.utils import split

input = """125 17"""

aoc_year = 2024
aoc_day = 11
input = aoc_lube.fetch(aoc_year,aoc_day)

def get_data():

    return input.split(" ")
def split(stone:str):
    left = stone[:int(len(stone)/2)]
    right = stone[int(len(stone)/2):]
    while right.startswith("0"):
        right = right[1:]
    if right == "":
        right = "0"
    return left,right

def reverse(ston, step, mem):
    if step == 0:
        return 1
    if (ston,step) in mem:
        return mem[(ston,step)]
    if ston == "0":
        result = reverse("1",step-1,mem)
    elif len(ston) % 2 == 0:
        left, right = split(ston)
        result = reverse(left,step-1,mem) + reverse(right,step-1,mem)
    else:
        result = reverse(str(int(ston)*2024), step - 1, mem)
    mem[(ston, step)] = result
    return result


def part1():

    stones = get_data()
    output = 0
    mem = {}
    for stone in stones:
        output += reverse(stone,25,mem)

    print(f"part 1 answer: {output}")
    return output


def part2():
    stones = get_data()
    output = 0
    mem = {}
    for stone in stones:
        output += reverse(stone,75,mem)

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

