import itertools
from collections import defaultdict

from helpers import *

pattern = "roygbv"


def build_dists(pattern):
    dists = {}
    for x in itertools.product(pattern, repeat=2):
        (src, dst) = x
        if src == dst:
            dists[x] = len(pattern)
        else:
            dists[x] = (pattern.index(dst) - pattern.index(src)) % len(pattern)
    return dists


def part1(data):
    input = data.strip()
    dists = build_dists(pattern)
    ans = 0
    for ptr in input:
        src = pattern[ans % len(pattern)]
        ans += dists[(src, ptr)]

    return ans


def part2(data):
    input = data.strip()
    dists = build_dists(pattern)
    best_dists = defaultdict(list)
    for x, v in dists.items():
        best_dists[x[0]].append((x[1], v))
    best_dists = {
        k: sorted(v, key=lambda x: x[1], reverse=True) for k, v in best_dists.items()
    }
    remaining = input
    ans = 0
    pos = 0
    while len(remaining) > 0:
        next = pattern[pos]
        for x in best_dists[next]:
            ind = remaining.find(x[0])
            if ind != -1:
                ans += x[1]
                pos = pattern.index(x[0])
                remaining = remaining[:ind] + remaining[ind + 1 :]
                break
    return ans


check(part1, "example.txt", 16)
check(part1, "example2.txt", 11)
run(part1, "input.txt")

check(part2, "vrvbvg", 33)
check(part2, "groovyyoyo", 55)
check(part2, "roygbvroygbvroygbv", 103)
run(part2, "input.txt")
