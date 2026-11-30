import re
import aoc_lube

aoc_year = 2023
aoc_day = 15
raw_data = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return raw_data.strip().split(',')


def hash(value):
    result = 0
    for char in value:
        result = ((result + ord(char)) * 17) % 256
    return result


def part1():
    return sum(hash(part) for part in get_data())


def part2():
    boxes = [[] for _ in range(256)]
    for part in get_data():
        split = re.match(r'^([a-z]+)([\-=\d]+)', part)
        label = split.group(1)
        box = boxes[hash(label)]
        if split.group(2).startswith('='):
            for i, lens in enumerate(box):
                if lens[0] == label:
                    box[i] = (label, int(split.group(2)[1:]))
                    break
            else:
                box.append((label, int(split.group(2)[1:])))
        else:
            for lens in box:
                if lens[0] == label:
                    box.remove(lens)
                    break
    return sum((i + 1) * (j + 1) * lens[1]
               for i, box in enumerate(boxes) for j, lens in enumerate(box))


if __name__ == "__main__":
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)