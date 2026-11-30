import re
import networkx as nx
import aoc_lube

aoc_year = 2023
aoc_day = 25
input = aoc_lube.fetch(aoc_year, aoc_day).splitlines()


def get_data():
    edges = {}
    graph = nx.DiGraph()
    for row in input:
        nodes = re.findall(r'\w{3}', row)
        source = nodes[0]
        edges.setdefault(source, set())
        for node in nodes[1:]:
            edges.setdefault(node, set()).add(source)
            edges[source].add(node)
    for source in edges:
        for node in edges[source]:
            graph.add_edge(source, node, capacity=1.0)
            graph.add_edge(node, source, capacity=1.0)
    return edges, graph


def part1():
    edges, graph = get_data()
    for source in edges:
        for node in edges:
            if source == node:
                continue
            cut, partition = nx.minimum_cut(graph, source, node)
            if cut == 3:
                return len(partition[0]) * len(partition[1])


def part2():
    # Day 25 has no separate computational puzzle for part 2.
    return None


if __name__ == '__main__':
    aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)