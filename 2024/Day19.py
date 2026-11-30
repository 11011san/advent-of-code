import functools

import aoc_lube

input = """r, wr, b, g, bwu, rb, gb, br

brwrr
bggr
gbbr
rrbgbr
ubwu
bwurrg
brgr
bbrgwb""".splitlines()


aoc_year = 2024
aoc_day = 19
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    parts = tuple(reversed(sorted(input[0].split(", "), key=len)))
    patterns = tuple(input[2:])

    return parts, patterns

def is_possible(pattern, parts,mem={}):
    if len(pattern) == 0:
        return True
    if pattern in mem:
        return mem[pattern]
    for part in parts:
        if len(part) > len(pattern):
            continue
        if part == pattern[:len(part)]:
            check = is_possible(pattern[len(part):], parts,mem)
            if check:
                mem[pattern] = True
                return True
    mem[pattern] = False
    return False

def number_possible(pattern, parts,mem={}):
    if len(pattern) == 0:
        return 1
    if pattern in mem:
        return mem[pattern]
    found = 0
    for part in parts:
        if len(part) > len(pattern):
            continue
        if part == pattern[:len(part)]:
            found += number_possible(pattern[len(part):], parts,mem)
    mem[pattern] = found
    return found



def part1():

    parts, patterns = get_data()

    output = 0

    for pattern in patterns:
        if is_possible(tuple(pattern), parts):
            output += 1

    print(f"part 1 answer: {output}")
    return output

def part2():

    parts, patterns = get_data()

    output = 0

    for pattern in patterns:
        output += number_possible(pattern, parts)

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

import time
start = time.time()
part1()
part2()
print(f": {(time.time() - start):.3f} seconds")