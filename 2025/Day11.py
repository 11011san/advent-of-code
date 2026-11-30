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
import aoc_lube
from aoc_lube import utils
import networkx as nx

input = """aaa: you hhh
you: bbb ccc
bbb: ddd eee
ccc: ddd eee fff
ddd: ggg
eee: out
fff: out
ggg: out
hhh: ccc fff iii
iii: out""".splitlines()

# part 2 exampl
input = """svr: aaa bbb
aaa: fft
fft: ccc
bbb: tty
tty: ccc
ccc: ddd eee
ddd: hub
hub: fff
eee: dac
dac: fff
fff: ggg hhh
ggg: out
hhh: out""".splitlines()

aoc_year = 2025
aoc_day = 11
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

# Add this helper function
def count_paths_dag(G, source, target):
    # Check if graph is actually a DAG to avoid infinite recursion
    if not nx.is_directed_acyclic_graph(G):
        raise ValueError("Graph has cycles! This method only works for DAGs.")

    @functools.cache
    def _count(u):
        if u == target:
            return 1
        return sum(_count(v) for v in G.successors(u))

    return _count(source)

def get_data():

    G = nx.DiGraph()
    for row in input:
        source, destinations = row.split(':')
        v = source.strip()
        for v1 in destinations.split(' '):
            G.add_edge(v, v1, capacity=1.0)
    return G

def part1():

    G = get_data()

    output = count_paths_dag(G,source='you', target='out')

    print(f"part 1 answer: {output}")
    return output



def part2():

    G = get_data()
    s_f = count_paths_dag(G,source='svr', target='fft')

    s_d = count_paths_dag(G, source='svr', target='dac')

    f_d = count_paths_dag(G, source='fft', target='dac')

    d_f = count_paths_dag(G, source='dac', target='fft')

    d_o = count_paths_dag(G, source='dac', target='out')

    f_o = count_paths_dag(G, source='fft', target='out')

    output = (s_f*f_d*d_o)+(s_d*d_f*f_o)

    print(f"part 2 answer: {output}")
    return output


aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

