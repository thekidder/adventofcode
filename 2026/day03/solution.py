import itertools

from helpers import *


def parse(input):
    return input.strip().split("\n")


def part1(data):
    input, w, h = parse_grid(data)
    xcoords = range(w)
    ycoords = range(h)
    coords = itertools.product(xcoords, ycoords)
    ans = 0
    for s in coords:
        for d in range(1, min(w - s[0] + 1, h - s[1] + 1)):
            e = vadd(s, (d, d))
            if (
                input[s] == "#"
                and input[e] == "#"
                and input[(s[0], e[1])] == "#"
                and input[(e[0], s[1])] == "#"
            ):
                ans += 1
    return ans


def part2(data):
    input, w, h = parse_grid(data)
    xcoords = range(w)
    ycoords = range(h)
    coords = itertools.product(xcoords, ycoords)
    found = set()
    for s in coords:
        for size in range(1, w + 1):
            for rot in range(size + 1):
                x_add = size - rot
                y_add = rot
                b = vadd(s, (x_add, y_add))
                c = vadd(b, (-y_add, x_add))
                d = vadd(c, (-x_add, -y_add))

                vec = tuple(sorted([s, b, c, d]))
                if vec in found:
                    continue

                if (
                    input[s] == "#"
                    and input[b] == "#"
                    and input[c] == "#"
                    and input[d] == "#"
                ):
                    found.add(vec)
    return len(found)


check(part1, "example.txt", 1)
check(part1, "example2.txt", 5)
check(part1, "example3.txt", 1)
run(part1, "input.txt")

check(part2, "example.txt", 1)
check(part2, "example6.txt", 1)
check(part2, "example3.txt", 5)
check(part2, "example4.txt", 6)
check(part2, "example5.txt", 196)
run(part2, "input.txt")
