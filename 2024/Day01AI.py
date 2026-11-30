import aoc_lube
from collections import Counter

aoc_year = 2024
aoc_day = 1


def fetch_input_data():
    return aoc_lube.fetch(aoc_year, aoc_day).splitlines()


def compute_total_distance(input_data):
    left_list, right_list = [], []

    # Divide input into two lists
    for line in input_data:
        left, right = map(int, line.split())
        left_list.append(left)
        right_list.append(right)

    # Sort both lists
    left_list.sort()
    right_list.sort()

    # Calculate the sum of distances
    total_distance = sum(abs(l - r) for l, r in zip(left_list, right_list))

    return total_distance


def compute_similarity_score(input_data):
    left_list, right_list = [], []

    # Fill lists from the input
    for line in input_data:
        left, right = map(int, line.split())
        left_list.append(left)
        right_list.append(right)

    # Count occurrences of each number in the right list
    right_count = Counter(right_list)

    # Calculate the similarity score
    similarity_score = sum(num * right_count[num] for num in left_list)

    return similarity_score


def part1():
    input_data = fetch_input_data()
    output = compute_total_distance(input_data)
    print(f"Part 1 answer: {output}")
    return output


def part2():
    input_data = fetch_input_data()
    output = compute_similarity_score(input_data)
    print(f"Part 2 answer: {output}")
    return output


# Submitting results
aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)