import heapq

import aoc_lube

aoc_year = 2023
aoc_day = 22
input = aoc_lube.fetch(aoc_year, aoc_day).strip().split("\n")


def incrementName(n):
    if n == '':
        return 'A'
    if n[-1:] != "Z":
        return n[:-1] + chr(ord(n[-1:]) + 1)
    return incrementName(n[:-1]) + "A"


def get_data():
    H, N = [], []
    n = "A"
    for b in input:
        s = b.split("~")
        ss = [int(t) for t in s[0].split(",")]
        se = [int(t) for t in s[1].split(",")]
        heapq.heappush(H, (min(se[2], ss[2]), n, ss, se))
        N.append(n)
        n = incrementName(n)
    S, S1, P = {}, {}, {}
    while H:
        minZ, name, ss, se = heapq.heappop(H)
        p = []
        if ss == se:
            p = [ss]
        else:
            for d in range(3):
                if ss[d] != se[d]:
                    break
            if ss[d] > se[d]:
                r = range(se[d], ss[d] + 1)
            else:
                r = range(ss[d], se[d] + 1)
            for p1 in r:
                t = ss.copy()
                t[d] = p1
                p.append(t)
        Dz = -1
        ground = False
        for dz in range(minZ + 1):
            for bp in p:
                assert type(bp) == type([]), f"not list bp = {bp}, dz = {dz}, p={p}, se = {se}, ss={ss}, name = {name}"
                if bp[2] - dz == 0:
                    ground = True
                if (bp[0], bp[1], bp[2] - dz) in P:
                    Dz = dz - 1
                    break
            if Dz != -1:
                break
            if ground:
                Dz = dz
                break
        assert Dz != -1, "cant find landing spot"
        for bp in p:
            P[(bp[0], bp[1], bp[2] - Dz)] = name
            if (bp[0], bp[1], bp[2] - Dz - 1) in P and P[(bp[0], bp[1], bp[2] - Dz - 1)] != name:
                if name not in S:
                    S[name] = set()
                S[name].add(P[(bp[0], bp[1], bp[2] - Dz - 1)])
                if P[(bp[0], bp[1], bp[2] - Dz - 1)] not in S1:
                    S1[P[(bp[0], bp[1], bp[2] - Dz - 1)]] = set()
                S1[P[(bp[0], bp[1], bp[2] - Dz - 1)]].add(name)
    return N, S, S1


def part1():
    N, S, S1 = get_data()
    output = set()
    for b in S:
        if len(S[b]) > 1:
            for b1 in S[b]:
                output.add(b1)
    for b in S:
        if len(S[b]) == 1:
            for n in S[b]:
                if n in output:
                    output.remove(n)
    for n in N:
        if n not in S1:
            output.add(n)
    return len(output)


def part2():
    N, S, S1 = get_data()

    def fall(n, fallList):
        if n not in S1:
            return fallList
        for n1 in S1[n]:
            if len(S[n1] - fallList) > 0:
                continue
            fallList.add(n1)
            fall(n1, fallList)
        return fallList

    output = 0
    for n in N:
        output += len(fall(n, set([n]))) - 1
    return output


if __name__ == "__main__":
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
    aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)