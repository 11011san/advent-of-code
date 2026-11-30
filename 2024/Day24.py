import copy
import json
import re
import heapq
import sys
import uuid

import networkx as nx
import sympy as sp
import aoc_lube
import collections
import functools
import math
from aoc_lube import utils

input = """x00: 1
x01: 0
x02: 1
x03: 1
x04: 0
y00: 1
y01: 1
y02: 1
y03: 1
y04: 1

ntg XOR fgs -> mjb
y02 OR x01 -> tnw
kwq OR kpj -> z05
x00 OR x03 -> fst
tgd XOR rvg -> z01
vdt OR tnw -> bfw
bfw AND frj -> z10
ffh OR nrd -> bqk
y00 AND y03 -> djm
y03 OR y00 -> psh
bqk OR frj -> z08
tnw OR fst -> frj
gnj AND tgd -> z11
bfw XOR mjb -> z00
x03 OR x00 -> vdt
gnj AND wpb -> z02
x04 AND y00 -> kjc
djm OR pbm -> qhw
nrd AND vdt -> hwm
kjc AND fst -> rvg
y04 OR y02 -> fgs
y01 AND x02 -> pbm
ntg OR kjc -> kwq
psh XOR fgs -> tgd
qhw XOR tgd -> z09
pbm OR djm -> kpj
x03 XOR y03 -> ffh
x00 XOR y04 -> ntg
bfw OR bqk -> z06
nrd XOR fgs -> wpb
frj XOR qhw -> z04
bqk OR frj -> z07
y03 OR x01 -> nrd
hwm AND bqk -> z03
tgd XOR rvg -> z12
tnw OR pbm -> gnj""".splitlines()

aoc_year = 2024
aoc_day = 24
input = aoc_lube.fetch(aoc_year, aoc_day).splitlines()


@functools.lru_cache(maxsize=None)
def get_data():
    registers = {}
    for i, line in enumerate(input):
        if line == "":
            break
        split = line.split(": ")
        registers[split[0]] = bool(int(split[1]))
    gates = {}
    for line in input[i + 1:]:
        split = re.findall(r"([\w\d]+)", line)
        gates[split[3]] = {"input": (split[0], split[2]), "operator": split[1]}
    return registers, gates


def compute(target, registers, gates):
    if target in registers:
        return registers[target]
    else:
        gate = gates[target]
        if gate["operator"] == "AND":
            registers[target] = compute(gate["input"][0], registers, gates) and compute(gate["input"][1], registers, gates)
        elif gate["operator"] == "OR":
            registers[target] = compute(gate["input"][0], registers, gates) or compute(gate["input"][1], registers, gates)
        elif gate["operator"] == "XOR":
            registers[target] = compute(gate["input"][0], registers, gates) ^ compute(gate["input"][1], registers, gates)
        else:
            assert False, "invalid operator"
        return registers[target]


def get_z_value(registers, gates):
    z_gates = sorted(filter(lambda gate: gate.startswith("z"), gates))
    output = 0
    registers = copy.deepcopy(registers)
    for i, z_gate in enumerate(z_gates):
        compute(z_gate, registers, gates)
        if registers[z_gate]:
            output += int(math.pow(2, i))

    return output


def part1():
    registers, gates = get_data()

    output = get_z_value(registers, gates)

    print(f"part 1 answer: {output}")
    return output


def find(reg1, reg2, op, gates):
    for gate in gates:
        if gates[gate]["operator"] == op and (reg1 in gates[gate]["input"] and reg2 in gates[gate]["input"]):
            return gate
    return None

def find_swaps(gates):
    swapped = set()
    c0 = None
    size = len(list(filter(lambda registry: registry.startswith("z"), gates.keys())))-1
    for i in range(size):
        n = f"{i:02d}"
        m1, n1, r1, z1, c1 = None, None, None, None, None

        # Half adder logic
        m1 = find(f"x{n}", f"y{n}", "XOR", gates)
        n1 = find(f"x{n}", f"y{n}", "AND", gates)

        if c0:
            r1 = find(c0, m1, "AND", gates)
            if not r1:
                m1, n1 = n1, m1
                swapped.add(tuple(sorted([m1, n1])))
                r1 = find(c0, m1, "AND", gates)

            z1 = find(c0, m1, "XOR", gates)

            if m1 and m1.startswith("z"):
                m1, z1 = z1, m1
                swapped.add(tuple(sorted([m1, z1])))

            if n1 and n1.startswith("z"):
                n1, z1 = z1, n1
                swapped.add(tuple(sorted([z1, n1])))

            if r1 and r1.startswith("z"):
                r1, z1 = z1, r1
                swapped.add(tuple(sorted([r1, z1])))

            c1 = find(r1, n1, "OR", gates)

        if c1 and c1.startswith("z") and c1 != "z45":
            c1, z1 = z1, c1
            swapped.add(tuple(sorted([c1, z1])))

        c0 = c1 if c0 else n1
    return swapped

def part2():
    registers, gates = get_data()

    swapped = find_swaps(gates)

    z_init = get_z_value(registers, gates)
    x = sum(int(math.pow(2, i)) if registers[stat]  else 0 for i, stat in
            enumerate((sorted(filter(lambda reg: reg.startswith("x"), registers)))))
    y = sum(int(math.pow(2, i)) if registers[stat]  else 0 for i, stat in
            enumerate((sorted(filter(lambda reg: reg.startswith("y"), registers)))))
    z_target = x + y
    for reg1, reg2 in swapped:
        gates[reg1], gates[reg2] = gates[reg2], gates[reg1]

    z_reset = get_z_value(registers, gates)
    assert z_reset == z_target, f"z_reset = {z_reset} z_target = {z_target}, z_init = {z_init}"

    output = ",".join(sorted(reg for swap in swapped for reg in swap))

    print(f"part 2 answer: {output}")

    return output


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
