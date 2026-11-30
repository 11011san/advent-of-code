import copy
import json
import re
import heapq
import sys
import uuid
import sympy as sp
import aoc_lube
import collections
import functools
import math
from aoc_lube import utils

input = """0:
###
##.
##.

1:
###
##.
.##

2:
.##
###
##.

3:
##.
###
##.

4:
###
#..
###

5:
###
.#.
###

4x4: 0 0 0 0 2 0
12x5: 1 0 1 0 2 2
12x5: 1 0 1 0 3 2""".splitlines()

aoc_year = 2025
aoc_day = 12
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def _shape_to_cells(shape_lines):
    cells = set()
    for y, line in enumerate(shape_lines):
        for x, ch in enumerate(line.strip("\n")):
            if ch == "#":
                cells.add((x, y))
    return cells

def _normalize(cells):
    minx = min(x for x, _ in cells)
    miny = min(y for _, y in cells)
    return frozenset((x - minx, y - miny) for x, y in cells)

def _rot90(cells):
    # rotate around origin: (x,y) -> (y, -x), then normalize
    return {(y, -x) for (x, y) in cells}


def _flip_x(cells):
    # mirror across Y-axis: (x,y) -> (-x, y)
    return {(-x, y) for (x, y) in cells}


def _orientations(base_cells):
    # 8 dihedral transforms, normalized & deduped
    seen = set()
    out = []
    cur = set(base_cells)
    for _ in range(4):
        for do_flip in (False, True):
            t = cur if not do_flip else _flip_x(cur)
            n = _normalize(t)
            if n not in seen:
                seen.add(n)
                out.append(n)
        cur = _rot90(cur)
    return out

def get_data():
    # Parse shapes: blocks like "k:" followed by 3 lines of diagram, separated by blank lines.
    shapes = {}
    i = 0
    n = len(input)

    # --- read shapes ---
    while i < n:
        line = input[i].strip()
        if not line:
            i += 1
            continue
        m = re.match(r"^(\d+):\s*$", line)
        if not m:
            break
        idx = int(m.group(1))
        i += 1

        diagram = []
        while i < n and input[i].strip() != "":
            diagram.append(input[i].rstrip("\n"))
            i += 1

        # Most likely 3x3, but don’t hardcode: accept any height.
        base = _shape_to_cells(diagram)
        shapes[idx] = _orientations(base)

        # consume blank line(s)
        while i < n and input[i].strip() == "":
            i += 1

    if not shapes:
        raise ValueError("No shapes parsed; input format unexpected.")

    shape_count = max(shapes) + 1
    # Ensure all indices exist in 0..max
    for k in range(shape_count):
        if k not in shapes:
            raise ValueError(f"Missing shape index {k} in input.")

    # --- read regions ---
    areas = []
    while i < n:
        line = input[i].strip()
        i += 1
        if not line:
            continue
        m = re.match(r"^(\d+)x(\d+):\s*(.*)$", line)
        if not m:
            continue
        w = int(m.group(1))
        h = int(m.group(2))
        counts = [int(x) for x in m.group(3).split()]
        if len(counts) != shape_count:
            raise ValueError(
                f"Region counts length {len(counts)} does not match number of shapes {shape_count}."
            )
        areas.append(((w, h), counts))

    return shapes, areas

def _placements_for_shape(W, H, oriented_cells):
    # oriented_cells is a frozenset of (x,y) >= 0 (normalized)
    maxx = max(x for x, _ in oriented_cells)
    maxy = max(y for _, y in oriented_cells)
    pw = maxx + 1
    ph = maxy + 1

    res = []
    for oy in range(H - ph + 1):
        for ox in range(W - pw + 1):
            mask = 0
            for x, y in oriented_cells:
                bx = ox + x
                by = oy + y
                bit = 1 << (by * W + bx)
                mask |= bit
            res.append(mask)
    return res

def _can_pack_region(W, H, shapes_orients, counts):
    # Precompute placement masks per shape type (including all orientations)
    placements = []
    areas = []
    for si, orients in enumerate(shapes_orients):
        allm = []
        for ocells in orients:
            allm.extend(_placements_for_shape(W, H, ocells))
        # Dedup identical masks (can happen if different orientations map to same placements)
        allm = list(set(allm))
        placements.append(allm)

        # area is number of filled cells in any orientation (same for all)
        areas.append(len(next(iter(orients))))

    total_area = sum(counts[i] * areas[i] for i in range(len(counts)))
    capacity = W * H
    if total_area > capacity:
        return False

    # Sort shape types by a static heuristic: larger pieces first, then fewer placements
    order = list(range(len(counts)))
    order.sort(key=lambda i: (-areas[i], len(placements[i])))

    counts = tuple(counts)
    full_mask_all_cells = (1 << (W * H)) - 1

    @functools.lru_cache(maxsize=None)
    def dfs(occ_mask, remaining_counts):
        remaining_area = 0
        for i in range(len(remaining_counts)):
            remaining_area += remaining_counts[i] * areas[i]
        empty_cells = capacity - occ_mask.bit_count()
        if remaining_area > empty_cells:
            return False
        if remaining_area == 0:
            return True

        # Pick next piece type: among remaining >0, pick minimum number of currently valid placements
        best_i = None
        best_valid = None
        best_len = None

        for i in order:
            if remaining_counts[i] == 0:
                continue
            valid = []
            for pm in placements[i]:
                if (pm & occ_mask) == 0:
                    valid.append(pm)
            L = len(valid)
            if L == 0:
                return False
            if best_len is None or L < best_len:
                best_len = L
                best_i = i
                best_valid = valid
                if best_len == 1:
                    break

        # Try placements for that piece
        lst = list(remaining_counts)
        lst[best_i] -= 1
        next_counts = tuple(lst)

        for pm in best_valid:
            if dfs(occ_mask | pm, next_counts):
                return True
        return False

    return dfs(0, counts)

def part1_1():
    shapes, areas = get_data()

    # Convert shapes dict -> list by index
    shapes_orients = [shapes[i] for i in range(len(shapes))]

    output = 0
    for (W, H), counts in areas:
        if _can_pack_region(W, H, shapes_orients, counts):
            output += 1

    print(f"part 1 answer: {output}")
    return output

def part1():
    shapes, areas = get_data()

    # Convert shapes dict -> list by index
    # shapes_orients = [shapes[i] for i in range(len(shapes))]

    output = 0
    for (W, H), counts in areas:
        p = 0
        for i in range(len(counts)):
            p += counts[i] * len(shapes[i][0])

        print(f"area: {W*H}, pieces: {p}, diff: {W*H-p}, procent: {(W*H-p)/p*100:.2f}%")

        if (W*H-p)/p*100 > 30:
            output += 1

    print(f"part 1 answer: {output}")
    return output

def part2():

    temp = get_data()


    output = 0


    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

