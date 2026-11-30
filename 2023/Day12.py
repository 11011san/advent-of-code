import aoc_lube
import re

aoc_year = 2023
aoc_day = 12
raw_input = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return raw_input.replace('\r\n', '\n').replace('\r', '\n').strip().split('\n')


def part1():
    input = get_data()
    output = 0

    def locations(spring_map, spring_numbers, middle, org):
        if len(spring_numbers) == 0:
            if re.search('(#)', spring_map):
                return 0
            else:
                print(org)
                return 1
        if len(spring_map) == 0:
            return 0
        if middle and spring_map[0] == '.':
            return 0
        temp = spring_numbers.copy()
        if spring_map[0] == '#':
            temp[0] -= 1
            if temp[0] == 0:
                if len(spring_map) >= 2:
                    if spring_map[1] == '#':
                        return 0
                    else:
                        return locations(spring_map[2:], temp[1:], False, org[:len(org) - len(spring_map)] + '#.' + org[len(org) - len(spring_map) + 2:])
                elif len(spring_numbers) == 1:
                    if re.search('(#)', spring_map[1:]):
                        return 0
                    else:
                        print(org)
                        return 1
                else:
                    return 0
            else:
                return locations(spring_map[1:], temp, True, org)
        if spring_map[0] == '?':
            temp[0] -= 1
            if temp[0] == 0:
                if len(spring_map) >= 2:
                    if spring_map[1] == '#':
                        if middle:
                            return 0
                        else:
                            return locations(spring_map[1:], spring_numbers, False, org[:len(org) - len(spring_map)] + '.' + org[len(org) - len(spring_map) + 1:])
                    elif middle:
                        return locations(spring_map[2:], temp[1:], False, org[:len(org) - len(spring_map)] + '#.' + org[len(org) - len(spring_map) + 2:])
                    else:
                        return locations(spring_map[2:], temp[1:], False, org[:len(org) - len(spring_map)] + '#.' + org[len(org) - len(spring_map) + 2:]) + locations(spring_map[1:], spring_numbers, False, org[:len(org) - len(spring_map)] + '.' + org[len(org) - len(spring_map) + 1:])
                elif len(spring_numbers) == 1:
                    if re.search('(#)', spring_map[1:]):
                        return 0
                    else:
                        print(org[:len(org) - len(spring_map)] + '#' + org[len(org) - len(spring_map) + 1:])
                        return 1
                else:
                    return 0
            elif middle:
                return locations(spring_map[1:], temp, True, org[:len(org) - len(spring_map)] + '#' + org[len(org) - len(spring_map) + 1:])
            else:
                return locations(spring_map[1:], temp, True, org[:len(org) - len(spring_map)] + '#' + org[len(org) - len(spring_map) + 1:]) + locations(spring_map[1:], spring_numbers, False, org[:len(org) - len(spring_map)] + '.' + org[len(org) - len(spring_map) + 1:])
        elif middle:
            return 0
        else:
            return locations(spring_map[1:], spring_numbers, False, org)
    for row in input:
        spring_map, spring_numbers = row.split(' ')
        spring_numbers = [int(x) for x in spring_numbers.split(',')]
        print(f'{spring_map} {spring_numbers}')
        t = locations(spring_map, spring_numbers, False, spring_map)
        print(t)
        output += t
    output_value = output
    print(f'part 1 answer: {output_value}')
    return output_value


def part2():
    input = get_data()
    output = 0
    mem = {}

    def locations(spring_map, spring_numbers, middle):
        nonlocal mem
        key = f'{spring_map}|{spring_numbers}|{middle}'
        if key not in mem:
            mem[key] = locations_comput(spring_map, spring_numbers, middle)
        return mem[key]

    def locations_comput(spring_map, spring_numbers, middle):
        if len(spring_numbers) == 0:
            if re.search('(#)', spring_map):
                return 0
            else:
                return 1
        if len(spring_map) == 0:
            return 0
        if middle and spring_map[0] == '.':
            return 0
        temp = spring_numbers.copy()
        if spring_map[0] == '#':
            temp[0] -= 1
            if temp[0] == 0:
                if len(spring_map) >= 2:
                    if spring_map[1] == '#':
                        return 0
                    else:
                        return locations(spring_map[2:], temp[1:], False)
                elif len(spring_numbers) == 1:
                    if re.search('(#)', spring_map[1:]):
                        return 0
                    else:
                        return 1
                else:
                    return 0
            else:
                return locations(spring_map[1:], temp, True)
        if spring_map[0] == '?':
            temp[0] -= 1
            if temp[0] == 0:
                if len(spring_map) >= 2:
                    if spring_map[1] == '#':
                        if middle:
                            return 0
                        else:
                            return locations(spring_map[1:], spring_numbers, False)
                    elif middle:
                        return locations(spring_map[2:], temp[1:], False)
                    else:
                        return locations(spring_map[2:], temp[1:], False) + locations(spring_map[1:], spring_numbers, False)
                elif len(spring_numbers) == 1:
                    if re.search('(#)', spring_map[1:]):
                        return 0
                    else:
                        return 1
                else:
                    return 0
            elif middle:
                return locations(spring_map[1:], temp, True)
            else:
                return locations(spring_map[1:], temp, True) + locations(spring_map[1:], spring_numbers, False)
        elif middle:
            return 0
        else:
            return locations(spring_map[1:], spring_numbers, False)
    for row in input:
        spring_map_org, spring_numbers_org = row.split(' ')
        spring_numbers_org = [int(x) for x in spring_numbers_org.split(',')]
        spring_map = spring_map_org
        spring_numbers = spring_numbers_org.copy()
        for i in range(0, 4):
            spring_map += '?' + spring_map_org
            spring_numbers += spring_numbers_org
        t = locations(spring_map, spring_numbers, False)
        mem = {}
        print(t)
        output += t
    output_value = output
    print(f'part 2 answer: {output_value}')
    return output_value


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
