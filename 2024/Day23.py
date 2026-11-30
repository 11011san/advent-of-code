import functools

import aoc_lube
import networkx as nx

input = """kh-tc
qp-kh
de-cg
ka-co
yn-aq
qp-ub
cg-tb
vc-aq
tb-ka
wh-tc
yn-cg
kh-ub
ta-co
de-co
tc-td
tb-wq
wh-td
ta-ka
td-qp
aq-cg
wq-ub
ub-vc
de-ta
wq-aq
wq-vc
wh-yn
ka-de
kh-ta
co-tc
wh-qp
tb-vc
td-yn""".splitlines()

aoc_year = 2024
aoc_day = 23
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

@functools.lru_cache(maxsize=None)
def get_groups():
    connections = [line.split("-") for line in input]
    G = nx.Graph()
    for connection in connections:
        G.add_edge(connection[0],connection[1])
    return [s for s in nx.enumerate_all_cliques(G) if len(s) > 2]

def part1():
    groups = get_groups()
    output = 0
    for group in groups:
        if len(group) != 3:
            continue
        for computer in group:
            if computer.startswith("t"):
                output += 1
                break

    print(f"part 1 answer: {output}")
    return output

def part2():
    groups = get_groups()
    groups_len = [len(s) for s in groups]
    bigest_i = groups_len.index(max(groups_len))
    output = ",".join(sorted(groups[bigest_i]))

    print(f"part 2 answer: {output}")
    return output

aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

