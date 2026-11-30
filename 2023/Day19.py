import aoc_lube

aoc_year = 2023
aoc_day = 19
raw_data = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return raw_data.strip().split('\n\n')


def get_flows(data=None):
    if data is None:
        data = get_data()
    flows = {}
    for flow in data[0].splitlines():
        name, rules = flow.split('{')
        flows[name] = []
        for rule in rules[:-1].split(','):
            if ':' in rule:
                condition, dest = rule.split(':')
                flows[name].append((condition[0], condition[1], int(condition[2:]), dest))
            else:
                flows[name].append(('x', '>', 0, rule))
    return flows


def part1():
    data = get_data()
    flows = get_flows(data)
    output = 0
    for row in data[1].splitlines():
        part = {key: int(value) for key, value in (x.split('=') for x in row[1:-1].split(','))}
        pos = 'in'
        while pos not in ('A', 'R'):
            for key, op, value, dest in flows[pos]:
                if (op == '>' and part[key] > value) or (op == '<' and part[key] < value):
                    pos = dest
                    break
        if pos == 'A':
            output += sum(part.values())
    return output


def part2():
    flows = get_flows()

    def find(part, flow):
        if flow == 'R':
            return 0
        if flow == 'A':
            result = 1
            for low, high in part.values():
                result *= high - low + 1
            return result
        result = 0
        for key, op, value, dest in flows[flow]:
            if op == '>':
                if part[key][0] > value:
                    result += find(part, dest)
                    part[key] = (0, 0)
                elif part[key][1] < value:
                    continue
                else:
                    temp = part.copy()
                    temp[key] = (value + 1, temp[key][1])
                    part[key] = (part[key][0], value)
                    result += find(temp, dest)
            else:
                if part[key][1] < value:
                    result += find(part, dest)
                    part[key] = (0, 0)
                elif part[key][0] > value:
                    continue
                else:
                    temp = part.copy()
                    temp[key] = (temp[key][0], value - 1)
                    part[key] = (value, part[key][1])
                    result += find(temp, dest)
        return result

    return find({key: (1, 4000) for key in 'xmas'}, 'in')


if __name__ == '__main__':
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)