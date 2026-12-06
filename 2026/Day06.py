import aoc_lube
import networkx
from sympy.physics.quantum.identitysearch import np

from timing import timed

input = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""".splitlines()

aoc_year = 2026
aoc_day = 6
input = aoc_lube.fetch(aoc_year,aoc_day).splitlines()

def get_data():

    items = {}
    for line in input:
        id, targets = line.split("-")
        items[int(id)] = [int(x) for x in targets.split(",")]
    return networkx.from_dict_of_lists(items)
@timed
def part1():

    output = networkx.center(get_data())[0]

    print(f"part 1 answer: {output}")
    return output

@timed
def part2():

    G = get_data()

    # Get a square of starting points and then reference all nodes from there
    start_cell = None
    for node in G.nodes:
        neighbors = list(G.neighbors(node))
        for i in range(len(neighbors)):
            for j in range(i+1,len(neighbors)):
                n1, n2 = neighbors[i], neighbors[j]
                common = [c for c in networkx.common_neighbors(G,n1,n2) if c != node]
                if common:
                    start_cell = (node, n1, n2, common[0])
                    break
            if start_cell:
                break
        if start_cell:
            break

    if not start_cell:
        assert False, "no start point"

    # set starting position
    n_c, n_e, n_n, n_ne = start_cell
    positions = {n_c: (0,0), n_e: (1,0), n_n: (0,1), n_ne: (1,1)}
    q = [n_c, n_e, n_n, n_ne]

    # only consernd about this 4 nodes so end if all are known
    key_nodes = {1, 2, 3, 2026}
    for n in positions:
        if n in key_nodes:
            key_nodes.remove(n)

    finished = False
    while q:
        # for every found node get there known/unknown neighbors
        current = q.pop(0)
        current_x, current_y = positions[current]
        known_neighbors = [n for n in G.neighbors(current) if n in positions]
        unknown_neighbors = [n for n in G.neighbors(current) if n not in positions]
        for unknown in unknown_neighbors:
            # for every unknown neighbor get there known neighbors to correlate with
            placed = False
            for known in known_neighbors:
                common = [c for c in networkx.common_neighbors(G,known, unknown) if c != current and c in positions]
                if common:
                    # if there is a common neighbor to current, unknown, and known that we know there position we can infer the position of unknown
                    c = common[0]
                    positions[unknown] = (current_x + positions[c][0] - positions[known][0], current_y + positions[c][1] - positions[known][1])
                    q.append(unknown)
                    placed = True
                    if unknown in key_nodes:
                        # check and see if we have found all the key nodes
                        key_nodes.remove(unknown)
                        if not key_nodes:
                            finished = True
                    break
            if not placed and G.degree(current) == 4:
                # if they don't share a common neighbor they on opposing sides of the current node if current node is fully connected
                for known in known_neighbors:
                    common = [c for c in networkx.common_neighbors(G,known, unknown) if c != current]
                    if not common:
                        # found neighbor that is not connected to each other except through current node
                        dx = positions[known][0] - current_x
                        dy = positions[known][1] - current_y
                        positions[unknown] = (current_x - dx, current_y - dy)
                        q.append(unknown)
                        if unknown in key_nodes:
                            # check and see if we have found all the key nodes
                            key_nodes.remove(unknown)
                            if not key_nodes:
                                finished = True
            if finished:
                break

        if finished:
            break

    # linger algebra to find the transformation matrix
    U = np.array([[positions[1][0],positions[1][1],1.0],[positions[2][0],positions[2][1],1.0],[positions[3][0],positions[3][1],1.0]])
    X = np.array([47.0,29.0,56.0])
    Y = np.array([30.0,59.0,35.0])

    if np.isclose(np.linalg.det(U),0):
        assert False, "singular matrix"

    tx = np.linalg.solve(U,X)
    ty = np.linalg.solve(U,Y)

    # find the coordinates of target node
    vec = np.array([positions[2026][0],positions[2026][1],1.0],)
    x = round(np.dot(tx,vec))
    y = round(np.dot(ty,vec))

    output = f"{x},{y}"
    print(f"part 2 answer: {output}")
    return output

def orient_position(positions, target):
    landmarks = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    origin_x, origin_y = positions[1]
    target_x, target_y = landmarks[1]
    matches = []

    for swap in (False, True):
        for x_sign in (-1, 1):
            for y_sign in (-1, 1):
                def transform(point):
                    x, y = point[0] - origin_x, point[1] - origin_y
                    if swap:
                        x, y = y, x
                    return target_x + x_sign * x, target_y + y_sign * y

                if all(transform(positions[node]) == known for node, known in landmarks.items()):
                    matches.append(transform(positions[target]))

    if not matches:
        raise ValueError("known node coordinates do not match any grid orientation")
    if len(set(matches)) != 1:
        raise ValueError("known node coordinates do not determine the target orientation")
    return matches[0]

@timed
def part2_2():
    G = get_data()

    # Get a square of starting points and then reference all nodes from there
    start_cell = None
    for node in [1, 2, 3]:
        neighbors = list(G.neighbors(node))
        for i in range(len(neighbors)):
            for j in range(i + 1, len(neighbors)):
                n1, n2 = neighbors[i], neighbors[j]
                common = [c for c in networkx.common_neighbors(G, n1, n2) if c != node]
                if common:
                    start_cell = (node, n1, n2, common[0])
                    break
            if start_cell:
                break
        if start_cell:
            break

    if not start_cell:
        assert False, "no start point"

    # set starting position
    n_c, n_e, n_n, n_ne = start_cell
    start_position = None
    if n_c == 1:
        start_position = (47, 30)
    elif n_c == 2:
        start_position = (29, 59)
    elif n_c == 3:
        start_position = (56, 35)
    positions = {n_c: start_position, n_e: (start_position[0] + 1, start_position[1]), n_n: (start_position[0],start_position[1] - 1), n_ne: (start_position[0] + 1, start_position[1] - 1)}
    q = [n_c, n_e, n_n, n_ne]

    # only consernd about this 4 nodes so end if all are known
    key_nodes = {1, 2, 3, 2026}
    for n in positions:
        if n in key_nodes:
            key_nodes.remove(n)

    finished = False
    while q:
        # for every found node get there known/unknown neighbors
        current = q.pop(0)
        current_x, current_y = positions[current]
        known_neighbors = [n for n in G.neighbors(current) if n in positions]
        unknown_neighbors = [n for n in G.neighbors(current) if n not in positions]
        for unknown in unknown_neighbors:
            # for every unknown neighbor get there known neighbors to correlate with
            placed = False
            for known in known_neighbors:
                common = [c for c in networkx.common_neighbors(G, known, unknown) if c != current and c in positions]
                if common:
                    # if there is a common neighbor to current, unknown, and known that we know there position we can infer the position of unknown
                    c = common[0]
                    positions[unknown] = (current_x + positions[c][0] - positions[known][0],
                                          current_y + positions[c][1] - positions[known][1])
                    q.append(unknown)
                    placed = True
                    if unknown in key_nodes:
                        # check and see if we have found all the key nodes
                        key_nodes.remove(unknown)
                        if not key_nodes:
                            finished = True
                    break
            if not placed and G.degree(current) == 4:
                # if they don't share a common neighbor they on opposing sides of the current node if current node is fully connected
                for known in known_neighbors:
                    common = [c for c in networkx.common_neighbors(G, known, unknown) if c != current]
                    if not common:
                        # found neighbor that is not connected to each other except through current node
                        dx = positions[known][0] - current_x
                        dy = positions[known][1] - current_y
                        positions[unknown] = (current_x - dx, current_y - dy)
                        q.append(unknown)
                        if unknown in key_nodes:
                            # check and see if we have found all the key nodes
                            key_nodes.remove(unknown)
                            if not key_nodes:
                                finished = True
            if finished:
                break

        if finished:
            break

    x, y = orient_position(positions, 2026)
    output = f"{x},{y}"
    print(f"part 2_2 answer: {output}")
    return output

part2()
part2_2()
aoc_lube.submit(aoc_year,aoc_day,1,part1,True)
aoc_lube.submit(aoc_year,aoc_day,2,part2,True)

