import aoc_lube


def get_data():
    # Set the appropriate Advent of Code year and day
    aoc_year = 2024
    aoc_day = 2
    # Fetch the input data from AoC using aoc_lube
    input_data = aoc_lube.fetch(aoc_year, aoc_day).splitlines()
    # Convert the input data into lists of integers
    reports = [list(map(int, line.split())) for line in input_data]
    return reports


def is_safe(report):
    # Determine initial direction of the report sequence
    direction = 1 if report[0] > report[1] else -1
    # Check each pair of adjacent levels
    for i in range(1, len(report)):
        diff = (report[i - 1] - report[i]) * direction
        # Check whether difference between levels is within bounds
        if not (1 <= diff <= 3):
            return False
    return True


def part1_solution():
    reports = get_data()
    safe_count = 0

    # Count reports that are initially safe
    for report in reports:
        if is_safe(report):
            safe_count += 1

    print(f"Part 1 answer: {safe_count}")
    return safe_count


def part2_solution():
    reports = get_data()
    safe_count = 0

    # Evaluate each report for safety considering the Problem Dampener
    for report in reports:
        if is_safe(report):
            safe_count += 1
            continue

        # Try removing each element from the report to see if it can be safe
        for i in range(len(report)):
            # Copy report and remove the ith element
            report_corrected = report[:i] + report[i + 1:]
            # Check if the corrected report is safe
            if is_safe(report_corrected):
                safe_count += 1
                break  # No need to check further if we already found it can be safe

    print(f"Part 2 answer: {safe_count}")
    return safe_count


# Submit solutions using aoc_lube
aoc_lube.submit(2024, 2, 1, part1_solution, True)
aoc_lube.submit(2024, 2, 2, part2_solution, True)
