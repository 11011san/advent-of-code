import aoc_lube

input = """7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9""".splitlines()

aoc_year = 2024
aoc_day = 2
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():
    reports = []
    for line in input:
        reports.append(list(map(int,line.split(" "))))
    return reports


def test_report(report):
    if report[0] > report[1]:
        dir = 1
    else:
        dir = -1
    safe = True
    for i in range(1, len(report)):
        diff = (report[i - 1] - report[i]) * dir
        if not (1 <= diff <= 3):
            safe = False
            break
    return safe

def part1():

    reports = get_data()

    output = 0

    for report in reports:
        if test_report(report):
            output += 1


    print(f"part 1 answer: {output}")
    return output


def part2():

    reports = get_data()

    output = 0

    for report in reports:
        if test_report(report):
            output += 1
        else:
            for i in range(0,len(report)):
                if test_report( report[:i] + report[i + 1:]):
                    output += 1
                    break

    print(f"part 2 answer: {output}")
    return output

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

