import math

from helpers import *


def shelter(grid, r):
    costs = {}
    open = {(r, 0, None)}
    while len(open):
        c, cost, prev = open.pop()
        costs[c] = (0, prev)
        if grid[c] == 'S':
            x = c
            while x != r and costs[x][1] != r:
                x = costs[x][1]
            return cost, c
        for n in cardinal_neighbors(c):
            if n in costs and costs[n][0] <= cost + 1:
                continue
            if grid[n] == '.' or grid[n] == 'S' or grid[n] == '@':
                open.add((n, cost+1, c))
    print('BFS ERROR')


def shelter_instructions(input):
    grid, w, h = input
    robots = [k for k,v in grid.items() if v == '@']
    ins = 0
    for r in robots:
        cost, _ = shelter(grid, r)
        ins += cost

    return ins


def part1(data):
    input = [parse_grid(t) for t in data.strip().split("\n\n")]
    ans = math.prod(map(shelter_instructions, input))
    return ans


def move(dir, grid, robot):
    c = vadd(dir, robot)
    if c in grid and grid[c] != '#':
        return c
    return robot

def gen(grid, cost, loc):
    for dir in cardinals:
        yield (cost + 1, tuple(move(dir, grid, r) for r in loc))


def est(_, start, end):
    return max(mhn_dist(*c) for c in zip(start, end))

def shelter_instructions2(input):
    grid, w, h = input
    robots = tuple(k for k,v in grid.items() if v == '@')
    shelters = tuple(shelter(grid, r)[1] for r in robots)

    cost, _ = a_star(
        grid,
        robots,  # starting location
        shelters,  # end location
        gen,  # fn that takes context, cost, loc and generates an iterable of (cost, loc) tuples
        est,  # fn that takes in context, start, end and returns an estimate of cost. estimate must not overestimate cost
    )
    return cost


def part2(data):
    input = [parse_grid(t) for t in data.strip().split("\n\n")]
    ans = math.prod(map(shelter_instructions2, input))
    return ans


check(part1, "example.txt", 48384)
run(part1, "input.txt")

check(part2, 'example.txt', 11424)
run(part2, 'input.txt')
