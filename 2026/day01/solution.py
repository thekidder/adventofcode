import itertools
import math

from helpers import *


def parse(input):
    return list(map(int, input.strip().split("\n")))


def solve(data, reverse=True):
    input = parse(data)
    input.sort()
    freq = {k: len(list(i)) for k, i in itertools.groupby(input)}
    top = sorted(freq.keys(), reverse=reverse, key=lambda x: freq[x])[:3]
    ans = math.prod(top)
    return ans


check(solve, "example.txt", 186276)
run(solve, "input.txt")

check(solve, "example.txt", 193050, reverse=False)
run(solve, "input.txt", reverse=False)
