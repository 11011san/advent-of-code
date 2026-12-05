import aoc_lube

from timing import timed

input = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

aoc_year = 2026
aoc_day = 5
input = aoc_lube.fetch(aoc_year,aoc_day)

def get_data():
    buttons = []
    for x in input.split(" "):
        x = x[1:-1]
        if len(x) == 1:
            buttons.append((int(x),'a'))
        elif x[0] == '*':
            buttons.append((int(x[1]),'*'))
        elif x[0] == '/':
            buttons.append((int(x[1]),'/'))
        elif x[1:3] == '->':
            buttons.append((int(x[0]),int(x[3])))
        elif x == 'oct':
            buttons.append((0,'o'))
        elif x == 'bksp':
            buttons.append((0,'b'))
        else:
            assert False, "Unknown button"
    return buttons

def apply_button(value, button):
    if button[1] == 'a':
        value = value*10+button[0]
    elif button[1] == '*':
        value *= button[0]
    elif button[1] == '/':
        value //= button[0]
    elif button[1] == 'o':
        value = int(oct(value)[2:])
    elif button[1] == 'b':
        value //= 10
    elif type(button[1]) == int:
        value = int(str(value).replace(str(button[0]), str(button[1])))
    else:
        assert False, "Unknown button"
    return value


def combinations(buttons, depth, value ,found):
    if value in found:
        return
    found.add(value)
    if depth == 0:
        return
    for button in buttons:
        next_value = apply_button(value, button)
        if next_value > 9999:
            continue
        combinations(buttons, depth-1, next_value, found)
    return

@timed
def part1():

    buttons = get_data()
    found = set()
    combinations(buttons, 3, 0, found)

    output = sum(found)

    print(f"part 1 answer: {output}")
    return output

@timed
def part2():

    buttons = get_data()
    found = set()
    values = [0]
    while True:
        if len(values) == 0:
            break
        value = values.pop()
        if value in found:
            continue
        found.add(value)
        for button in buttons:
            next_value = apply_button(value, button)
            if next_value > 9999:
                continue
            values.append(next_value)

    output = sum(found)

    print(f"part 2 answer: {output}")
    return output

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

