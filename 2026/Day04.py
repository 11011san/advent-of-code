import re

import aoc_lube

from timing import timed

input = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???""".splitlines()

aoc_year = 2026
aoc_day = 4
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

wild = '?'
instructions = ['(r|\\?)','(o|\\?)','(y|\\?)','(g|\\?)','(b|\\?)','(v|\\?)']
refrense = {'r':0, 'o':1, 'y':2, 'g':3,'b':4,'v':5}

def get_data():

    return input

def next_code(command_id,limit):
    if len(command_id) == 0:
        return [limit[0]]
    if command_id[-1] == limit[-1]:
        command_id = next_code(command_id[0:-1],limit)
        command_id.append(limit[0])
        return command_id

    index = limit.index(command_id[-1])
    command_id[-1] = limit[index+1]
    return command_id
def patern(command_id):
    parts = [instructions[x] for x in command_id]
    full = ''.join(parts)
    prefixes = '|'.join(''.join(parts[:i]) for i in range(1, len(parts)))
    return f'(?:{full})*(?:{prefixes})?' if prefixes else f'(?:{full})*'


@timed
def part1_regex():

    barcodes = get_data()
    output = 0
    for code in barcodes:
        limit = set(code)
        if '?' in code:
            limit.remove('?')
        limit = [refrense[x] for x in limit]
        if len(limit) == 0:
            command_id = [0]
            print(f"input: {code}, command_id: {command_id}, pattern: {patern(command_id)}")
            output += 1
            continue
        command_id= [limit[0]]
        while not re.fullmatch(patern(command_id),code):
            command_id = next_code(command_id, limit)
        print(f"input: {code}, command_id: {command_id}, pattern: {patern(command_id)}")
        output += len(command_id)

    print(f"part 1 answer: {output}")
    return output


@timed
def part2_regex():

    code = ''.join(get_data())


    output = 0
    limit = set(code)
    if '?' in code:
        limit.remove('?')
    limit = [refrense[x] for x in limit]
    command_id = [limit[0]]
    while not re.fullmatch(patern(command_id), code):
        command_id = next_code(command_id, limit)
    print(f"input: {code}, command_id: {command_id}, pattern: {patern(command_id)}")
    output += len(command_id)

    print(f"part 2 answer: {output}")
    return output

def validator(barcode, instruction):
    for i, char in enumerate(barcode):
        assert char == '?' or (char == instruction[i % len(instruction)])

def count(line):
    unique = set()
    hashmap = {}
    for i, char in enumerate(line):
        if char == '?': continue
        unique.add(char)
        hashmap[i] = char

    for length in range(max(len(unique), 1), len(line) + 1):
        possible_code = [""] * length  # Figuring out the code that works
        for index, char in hashmap.items():
            index %= length
            if possible_code[index] == "":
                possible_code[index] = char
            if possible_code[index] != char:
                break  # An instruction of this size cannot exist!
        else:
            # We did not break. The length was valid and we have a possible instruction length
            validator(line, possible_code)  # No error raised!
            return length
            break
    assert False, "No valid instruction length found"

@timed
def part1():

    data = get_data()
    counter = 0

    for line in data:
        counter += count(line)

    print(f"part 1 answer: {counter}")
    return counter

@timed
def part2():

    data = ''.join(get_data())

    counter = count(data)

    print(f"part 2 answer: {counter}")
    return counter

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

