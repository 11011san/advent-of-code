import aoc_lube

# Constants
AOC_YEAR = 2024
AOC_DAY = 5

# Main input retrieval logic
input_lines = aoc_lube.fetch(AOC_YEAR, AOC_DAY).splitlines()


def initialize_rule(rules, key):
    if key not in rules:
        rules[key] = {"before": [], "after": []}
    return rules


def parse_input():
    rules = {}
    lists = []
    parsing_rules = True
    for line in input_lines:
        if not line:
            parsing_rules = False
            continue
        if parsing_rules:
            before, after = map(int, line.split("|"))
            rules = initialize_rule(rules, before)
            rules = initialize_rule(rules, after)
            rules[before]["before"].append(after)
            rules[after]["after"].append(before)
        else:
            lists.append(list(map(int, line.split(","))))
    return rules, lists


def check_order(order, rules):
    for current_index in range(len(order)):
        current_value = order[current_index]
        for comparison_index in range(len(order)):
            if comparison_index == current_index:
                continue
            comparison_value = order[comparison_index]
            if (comparison_index < current_index and comparison_value in rules[current_value]["before"]) or \
                    (comparison_index > current_index and comparison_value in rules[current_value]["after"]):
                return False
    return True


def calculate_midpoint(order):
    return order[len(order) // 2]


def part1():
    rules, lists = parse_input()
    output = sum(calculate_midpoint(order) for order in lists if check_order(order, rules))
    print(f"Part 1 answer: {output}")
    return output


def reorder(order, rules):
    for page in range(len(order)):
        for check in range(len(order)):
            if check == page:
                continue
            if (check < page and order[check] in rules[order[page]]["before"]) or \
                    (check > page and order[check] in rules[order[page]]["after"]):
                order[check], order[page] = order[page], order[check]
                return order
    return order


def part2():
    rules, lists = parse_input()
    output = 0
    for order in lists:
        while not check_order(order, rules):
            order = reorder(order, rules)
        output += calculate_midpoint(order)
    print(f"Part 2 answer: {output}")
    return output


# Submit results using aoc_lube library
aoc_lube.submit(AOC_YEAR, AOC_DAY, 1, part1, True)
aoc_lube.submit(AOC_YEAR, AOC_DAY, 2, part2, True)
