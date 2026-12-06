import copy
from collections import defaultdict

from helpers import *


def parse(input):
    r = defaultdict(set)
    for l in input.strip().split("\n"):
        lhs, rhs = l.split("-")
        r[int(lhs)].update(map(int, rhs.split(",")))
        for x in r[int(lhs)]:
            r[x].add(int(lhs))
    return r


def part1(data):
    input = parse(data)

    round = 0
    while len(input) > 1:
        edges = set()
        for n in input:
            if len(input[n]) < 4:
                edges.add(n)
        for n in edges:
            for e in input[n]:
                input[e].remove(n)
            del input[n]
        found = edges & {1, 2, 3}
        if len(found) > 0:
            print(f"found {found} in round {round}")
        round += 1
    return next(iter(input))


def advance_edge(curr, prev, connections):
    return next(
        n for n in connections[curr] if n != prev and len(connections[n]) < 4
    ), curr


def remove_nodes(connections, nodes):
    for n in nodes:
        for c in connections[n]:
            connections[c] -= {n}
        del connections[n]


def get_coord(ref, edges, coords):
    for k,v in edges.items():
        if coords[ref][0] == k[0] or coords[ref][1] == k[1]:
            return vadd(coords[ref], v)
    print('ERROR')


def part2(data):
    input = parse(data)
    start = next(k for k, v in input.items() if len(v) == 2)

    prev_node = start
    curr_node = next(iter(input[prev_node]))

    coords = {prev_node: (0, 0), curr_node: (1, 0)}
    directions = ((1, 0), (0, 1), (-1, 0), (0, -1))
    direction_index = 0

    edge_nodes = {curr_node, prev_node}

    curr_connections = copy.deepcopy(input)
    size = 0

    while curr_node != start:
        curr_node, prev_node = advance_edge(curr_node, prev_node, input)
        coords[curr_node] = vadd(coords[prev_node], directions[direction_index])
        size = max(size, coords[curr_node][0])
        edge_nodes.add(curr_node)
        if len(input[curr_node]) == 2:
            direction_index += 1

    edges = {
        (0, None): (1, 0),
        (None, 0): (0, 1),
        (size, None): (-1, 0),
        (None, size): (0, -1),
    }

    while len(curr_connections) > 0:
        remove_nodes(curr_connections, edge_nodes)

        # center node
        if len(curr_connections) == 1:
            curr_node = next(iter(curr_connections.keys()))
            edge_connection = next(n for n in input[curr_node] if n not in curr_connections[curr_node])
            print(f'got edge {edge_connection} from center {curr_node}')
            coords[curr_node] = get_coord(edge_connection, edges, coords)
            break

        start = next(k for k, v in curr_connections.items() if len(v) == 2)
        prev_node = start
        curr_node = next(iter(curr_connections[prev_node]))
        edge_nodes = {curr_node, prev_node}

        edge_connection = next(n for n in input[prev_node] if n not in curr_connections[prev_node])
        coords[prev_node] = get_coord(edge_connection, edges, coords)
        edge_connection = next(n for n in input[curr_node] if n not in curr_connections[curr_node])
        coords[curr_node] = get_coord(edge_connection, edges, coords)

        while curr_node != start:
            curr_node, prev_node = advance_edge(curr_node, prev_node, curr_connections)
            # print(curr_node)
            # print(input[curr_node], curr_connections[curr_node])
            edge_connection = next(n for n in input[curr_node] if n not in curr_connections[curr_node])
            # print(f'got edge {edge_connection} from {curr_node}')
            coords[curr_node] = get_coord(edge_connection, edges, coords)
            edge_nodes.add(curr_node)
        # advange edges
        next_edges = {}
        for k,v in edges.items():
            if k[0] == None:
                next_edges[(None, k[1] + v[1])] = v
            else:
                next_edges[(k[0] + v[0], None)] = v
        edges = next_edges

    pts = [coords[1], coords[2], coords[3]]
    refs = [(47,30), (29,59), (56,35)]

    s_x = int((refs[0][0] - refs[1][0]) / (pts[0][0] - pts[1][0]))
    s_y = int((refs[0][1] - refs[1][1]) / (pts[0][1] - pts[1][1]))
    t_x = refs[0][0] - s_x * pts[0][0]
    t_y = refs[0][1] - s_y * pts[0][1]

    ans = (coords[2026][0] * s_x + t_x, coords[2026][1] * s_y + t_y)

    return f"{ans[0]},{ans[1]}"


check(part1, "example.txt", 6)
run(part1, "input.txt")

run(part2, "input.txt")
