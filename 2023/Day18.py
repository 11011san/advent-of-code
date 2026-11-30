import re
import sys

import aoc_lube

aoc_year = 2023
aoc_day = 18
raw_data = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return raw_data.strip().split("\n")


def length(x, y, i, j):
    if x == i:
        return abs(y - j)
    return abs(x - i)


def lagoon(encoded):
    x, y = 0, 0
    X, Y = [], []
    for row in get_data():
        if encoded:
            s = re.findall(r"\(#([0-9,1-f]{6})\)", row)
            d = convert(s[0][5:])
            l = int(s[0][:5], 16)
        else:
            s = row.split(" ")
            d, l = s[0], int(s[1])
        if d == "U":
            y -= l
        elif d == "D":
            y += l
        elif d == "R":
            x += l
        elif d == "L":
            x -= l
        X.append(x)
        Y.append(y)

    a = (Y[len(X) - 1] + Y[0]) * (X[len(X) - 1] - X[0])
    b = length(X[len(X) - 1], Y[len(X) - 1], X[0], Y[0])
    for i in range(len(X) - 1):
        a += (Y[i] + Y[i + 1]) * (X[i] - X[i + 1])
        b += length(X[i], Y[i], X[i + 1], Y[i + 1])
    a = a // 2
    return a + (0.5 * b) + 1


def coordinates(encoded):
    x, y = 0, 0
    X, Y = [], []
    for row in get_data():
        if encoded:
            s = re.findall(r"\(#([0-9,1-f]{6})\)", row)
            d = convert(s[0][5:])
            l = int(s[0][:5], 16)
        else:
            s = row.split(" ")
            d, l = s[0], int(s[1])
        for i in range(0, l):
            if d == "U":
                y -= 1
            elif d == "D":
                y += 1
            elif d == "R":
                x += 1
            elif d == "L":
                x -= 1
            X.append(x)
            Y.append(y)
    return X, Y


def convert(param):
    if param == "0":
        return "R"
    if param == "1":
        return "D"
    if param == "2":
        return "L"
    if param == "3":
        return "U"
    assert False, "what direction"


def make_image(X, Y):
    maxX, minX = max(X), min(X)
    maxY, minY = max(Y), min(Y)
    lenX = maxX - minX + 1
    lenY = maxY - minY + 1
    image = [["." for x in range(0, lenX)] for y in range(0, lenY)]
    for i in range(0, len(X)):
        image[Y[i] - minY][X[i] - minX] = "#"
    return image, lenX, lenY


def flood_lagoon(encoded):
    sys.setrecursionlimit(1300000)
    X, Y = coordinates(encoded)
    image, lenX, lenY = make_image(X, Y)
    output = 0

    def fill(x, y):
        if not (0 <= x < lenX and 0 <= y < lenY):
            return
        if image[y][x] == "#":
            return
        image[y][x] = "#"
        fill(x + 1, y)
        fill(x - 1, y)
        fill(x, y + 1)
        fill(x, y - 1)

    for y, row in enumerate(image):
        found = False
        for x, char in enumerate(row):
            if char == '#' and not found:
                found = True
            elif char == '#' and found:
                break
            elif found:
                fill(x, y)
    for row in image:
        for char in row:
            if char == "#":
                output += 1
    return output


def part1():
    return flood_lagoon(False)


def part2():
    return flood_lagoon(True)


def part1_scanline():
    sys.setrecursionlimit(1300000)
    X, Y = coordinates(False)
    image, lenX, lenY = make_image(X, Y)
    output = 0

    def direction(x, y):
        if y == 0:
            return "D"
        elif y == lenY - 1:
            return "U"
        else:
            if image[y + 1][x] == "#" and image[y - 1][x] == "#":
                return "S"
            elif image[y + 1][x] == "#":
                return "D"
            else:
                return "U"

    for y, row in enumerate(image):
        inside = False
        check = False
        for x, char in enumerate(row):
            if char == '#':
                output += 1
                if not check:
                    ds = direction(x, y)
                if ds == "S":
                    inside = not inside
                else:
                    check = True
            elif check:
                de = direction(x - 1, y)
                if de != ds:
                    inside = not inside
                check = False
                if inside:
                    image[y][x] = "I"
                    output += 1
            elif inside:
                image[y][x] = "I"
                output += 1
    return output


def part2_scanline():
    sys.setrecursionlimit(1300000)
    X, Y = coordinates(True)
    maxX, minX = max(X), min(X)
    maxY, minY = max(Y), min(Y)
    lenX = maxX - minX + 1
    lenY = maxY - minY + 1
    C = [[]] * lenY
    for i in range(0, len(X)):
        if not C[Y[i]]:
            C[Y[i]] = []
        C[Y[i]].append(X[i])
    for row in C:
        row.sort()
    output = 0

    def direction(x, y):
        if y == 0:
            return "D"
        elif y == lenY - 1:
            return "U"
        else:
            top = False
            bottom = False
            for cell in C[y - 1]:
                if cell == C[y][x]:
                    top = True
                    break
                elif cell > C[y][x]:
                    break
            for cell in C[y + 1]:
                if cell == C[y][x]:
                    bottom = True
                    break
                elif cell > C[y][x]:
                    break
            if top and bottom:
                return "S"
            elif bottom:
                return "D"
            else:
                return "U"

    for y, row in enumerate(C):
        inside = False
        check = False
        for x, char in enumerate(row):
            if x == len(row) - 1:
                break
            if row[x + 1] == char + 1:
                output += 1
                if not check:
                    ds = direction(x, y)
                if ds == "S":
                    inside = not inside
                else:
                    check = True
            elif check:
                de = direction(x - 1, y)
                if de != ds:
                    inside = not inside
                check = False
                if inside:
                    output += C[y][x + 1] - char
                    inside = not inside
            elif inside:
                output += row[x + 1] - char
                inside = not inside
    return output


def part1_formula():
    return lagoon(False)


def part2_formula():
    return lagoon(True)


if __name__ == "__main__":
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)