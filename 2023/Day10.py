import aoc_lube
import re
import sys

aoc_year = 2023
aoc_day = 10
raw_input = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return [line + '\n' for line in raw_input.splitlines()]


def part1():
    input = get_data()
    posX = 0
    posY = 0
    steps = -1
    for i, row in enumerate(input):
        found = re.search('(S)', row)
        if found:
            posY = i
            posX = found.start(1)
            break
    print(f'start at Y={posY}, X={posX}, {input[posY][posX]}')

    def change(X, Y):
        nonlocal posX
        nonlocal prePosX
        prePosX = posX
        posX += X
        nonlocal posY
        nonlocal prePosY
        prePosY = posY
        posY += Y
        assert (posX, posY) not in positions, f'in loop at {posX},{posY}'
        positions.append((posX, posY))
    prePosX = posX
    prePosY = posY
    positions = []
    while True:
        step = input[posY][posX]
        steps += 1
        if steps % 100:
            print(steps)
        assert steps < 20000, 'impossible'
        if step == 'S' and steps != 0:
            break
        if step == 'S':
            if input[posY + 1][posX] == '|' or input[posY + 1][posX] == 'L' or input[posY + 1][posX] == 'J':
                posY += 1
                continue
            if input[posY - 1][posX] == '|' or input[posY - 1][posX] == 'F' or input[posY - 1][posX] == '7':
                posY -= 1
                continue
            if input[posY][posX + 1] == '-' or input[posY][posX + 1] == '7' or input[posY][posX + 1] == 'J':
                posX += 1
                continue
            if input[posY][posX - 1] == '-' or input[posY][posX - 1] == 'L' or input[posY][posX - 1] == 'F':
                posX -= 1
                continue
            assert '----Cant find a starting pos----'
        if step == 'F':
            if posY != prePosY:
                change(1, 0)
            else:
                change(0, 1)
            continue
        if step == '7':
            if posY != prePosY:
                change(-1, 0)
            else:
                change(0, 1)
            continue
        if step == 'J':
            if posY != prePosY:
                change(-1, 0)
            else:
                change(0, -1)
            continue
        if step == 'L':
            if posY != prePosY:
                change(1, 0)
            else:
                change(0, -1)
            continue
        if step == '-':
            if posX < prePosX:
                change(-1, 0)
            else:
                change(1, 0)
            continue
        if step == '|':
            if posY < prePosY:
                change(0, -1)
            else:
                change(0, 1)
            continue
        assert False, f"I'm lost from {prePosX}, {prePosY} to {posX}, {posY}"
    output_value = int(steps / 2)
    print(f'part 1 answer: {output_value}')
    return output_value


def part2():
    sys.setrecursionlimit(20000)
    input = get_data()
    posX = 0
    posY = 0
    steps = -1
    for i, row in enumerate(input):
        found = re.search('(S)', row)
        if found:
            posY = i
            posX = found.start(1)
            break
    print(f'start at Y={posY}, X={posX}, {input[posY][posX]}')

    def change(X, Y):
        nonlocal posX
        nonlocal prePosX
        nonlocal posY
        nonlocal prePosY
        nonlocal positions
        positions.append((posX, posY))
        prePosX = posX
        posX += X
        prePosY = posY
        posY += Y
        assert input[posY][posX] == 'S' or (posX, posY) not in positions, f'in loop at {posX},{posY}'
    maxX = len(input[0])
    maxY = len(input)

    def fina_area(x, y, side):
        if (x, y) in positions:
            return
        nonlocal maxX
        nonlocal maxY
        if not 0 <= x < maxX or not 0 <= y < maxY:
            return
        nonlocal left_area
        nonlocal right_area
        if side == 'L':
            area = left_area
            not_area = right_area
        else:
            area = right_area
            not_area = left_area
        if (x, y) in not_area:
            assert False, f'This is not working x={x}, y={y}'
        if (x, y) in area:
            return
        area.append((x, y))
        input[y] = input[y][:x] + ('I' if side == 'R' else 'O') + input[y][x + 1:]
        fina_area(x, y + 1, side)
        fina_area(x, y - 1, side)
        fina_area(x + 1, y, side)
        fina_area(x - 1, y, side)
    prePosX = posX
    prePosY = posY
    positions = []
    positions.append((posX, posY))
    while True:
        step = input[posY][posX]
        steps += 1
        assert steps < 20000, 'impossible'
        if step == 'S' and steps != 0:
            break
        if step == 'S':
            if input[posY + 1][posX] == '|' or input[posY + 1][posX] == 'L' or input[posY + 1][posX] == 'J':
                posY += 1
                continue
            if input[posY - 1][posX] == '|' or input[posY - 1][posX] == 'F' or input[posY - 1][posX] == '7':
                posY -= 1
                continue
            if input[posY][posX + 1] == '-' or input[posY][posX + 1] == '7' or input[posY][posX + 1] == 'J':
                posX += 1
                continue
            if input[posY][posX - 1] == '-' or input[posY][posX - 1] == 'L' or input[posY][posX - 1] == 'F':
                posX -= 1
                continue
            assert '----Cant find a starting pos----'
        if step == 'F':
            if posY != prePosY:
                change(1, 0)
            else:
                change(0, 1)
            continue
        if step == '7':
            if posY != prePosY:
                change(-1, 0)
            else:
                change(0, 1)
            continue
        if step == 'J':
            if posY != prePosY:
                change(-1, 0)
            else:
                change(0, -1)
            continue
        if step == 'L':
            if posY != prePosY:
                change(1, 0)
            else:
                change(0, -1)
            continue
        if step == '-':
            if posX < prePosX:
                change(-1, 0)
            else:
                change(1, 0)
            continue
        if step == '|':
            if posY < prePosY:
                change(0, -1)
            else:
                change(0, 1)
            continue
        assert False, f"I'm lost from {prePosX}, {prePosY} to {posX}, {posY}"
    print(f'midpoint is {steps / 2}')
    left_area = []
    right_area = []
    side = 'R'
    x = 0
    y = 1
    for i, pos in enumerate(positions):
        if i == 0:
            continue
        prepos = positions[i - 1]
        if i + 1 < len(positions):
            nextpos = positions[i + 1]
        else:
            nextpos = positions[i]
        if prepos[x] != pos[x]:
            if prepos[x] < pos[x]:
                fina_area(pos[x], pos[y] - 1, 'R')
                fina_area(pos[x], pos[y] + 1, 'L')
                if pos[x] + 1 != nextpos[x]:
                    if pos[y] < nextpos[y]:
                        fina_area(pos[x] + 1, pos[y], 'R')
                    else:
                        fina_area(pos[x] + 1, pos[y], 'L')
            else:
                fina_area(pos[x], pos[y] - 1, 'L')
                fina_area(pos[x], pos[y] + 1, 'R')
                if pos[x] + 1 != nextpos[x]:
                    if pos[y] < nextpos[y]:
                        fina_area(pos[x] + 1, pos[y], 'L')
                    else:
                        fina_area(pos[x] + 1, pos[y], 'R')
        elif prepos[y] < pos[y]:
            fina_area(pos[x] + 1, pos[y], 'R')
            fina_area(pos[x] - 1, pos[y], 'L')
            if pos[y] + 1 != nextpos[y]:
                if pos[x] < nextpos[x]:
                    fina_area(pos[x], pos[y] + 1, 'L')
                else:
                    fina_area(pos[x], pos[y] + 1, 'R')
        else:
            fina_area(pos[x] + 1, pos[y], 'L')
            fina_area(pos[x] - 1, pos[y], 'R')
            if pos[y] + 1 != nextpos[y]:
                if pos[x] < nextpos[x]:
                    fina_area(pos[x], pos[y] + 1, 'L')
                else:
                    fina_area(pos[x], pos[y] + 1, 'R')
    output_value = len(right_area)
    print(f'part 2 answer: {output_value}')
    return output_value


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
