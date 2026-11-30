import json
import math

import aoc_lube

aoc_year = 2023
aoc_day = 20
raw_data = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return raw_data.strip().split("\n")


def modules():
    M = {}
    for row in get_data():
        t = row.split(" -> ")
        if t[0] == "broadcaster":
            M[t[0]] = {"type": "b", "output": t[1].split(", ")}
        else:
            name, type = t[0][1:], t[0][0]
            if type == "%":
                M[name] = {"type": type, "output": t[1].split(", "), "state": False}
            else:
                M[name] = {"type": type, "output": t[1].split(", ")}
    for m in M:
        if M[m]["type"] == "&":
            M[m]["input"] = {}
            for m1 in M:
                if m in M[m1]["output"]:
                    M[m]["input"][m1] = False
    return M


def press(M, callback=None):
    high, low = 0, 1
    L = [("broadcaster", False, "button")]
    while L:
        step = L.pop(0)
        pulse_in = step[1]
        if callback is not None:
            callback(step)
        if step[0] not in M:
            continue
        m = M[step[0]]
        if m["type"] == "b":
            pulse_out = pulse_in
        elif m["type"] == "%":
            if pulse_in:
                continue
            pulse_out = not m["state"]
            m["state"] = not m["state"]
        elif m["type"] == "&":
            m["input"][step[2]] = pulse_in
            pulse_out = not all(m["input"].values())
        if pulse_out:
            high += len(m["output"])
        else:
            low += len(m["output"])
        for m1 in m["output"]:
            L.append((m1, pulse_out, step[0]))
    return high, low


def part1():
    M = modules()
    mem = {}
    for time in range(1000):
        high, low = press(M)
        state = json.dumps(M, sort_keys=True)
        if state in mem:
            break
        mem[state] = (time, high, low)
    T = {mem[state][0]: mem[state] for state in mem}
    high = low = 0
    for time in range(1000):
        high += T[time % len(T)][1]
        low += T[time % len(T)][2]
    return high * low


def part2():
    M = modules()
    for m in M:
        if "rx" in M[m]["output"]:
            output_node = m
            break
    init, period = {}, {}
    for time in range(1, 10 ** 8):
        def observe(step):
            if step[0] in M[output_node]["input"] and not step[1]:
                if step[0] not in init:
                    init[step[0]] = time
                elif step[0] not in period:
                    period[step[0]] = time - init[step[0]]

        press(M, observe)
        if len(period.keys()) == len(M[output_node]["input"].keys()):
            break
    ans = 1
    for x in period.values():
        ans = (x * ans) // math.gcd(x, ans)
    return ans


if __name__ == "__main__":
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)