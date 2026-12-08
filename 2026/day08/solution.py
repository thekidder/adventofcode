import functools
import itertools
import math
import re
import sys
from collections import Counter, defaultdict

from helpers import *

# regex example
# pattern = re.compile('(\d+),(\d+) -> (\d+),(\d+)')
# m = line_pattern.match(line)
# x = int(m.group(1)) # 0 is the entire capture group


def parse(input):
    seed, start, length = input.strip().split("\n")
    return seed.split(':')[-1].strip(), int(start.split(':')[-1]), int(length.split(':')[-1])


def part1(data):
    seed, start, length = parse(data)
    pw = seed
    step = 0
    while len(pw) < start + length:
        pw += pw[step:step+step+1][::-1]
        step += 1
    return pw[start-1:start+length-1]


def get_seq(seed, start):
    if start < len(seed):
        return seed[start]
    i = start
    seq = (-1.0 + math.sqrt(1.0 + 8.0*(i - len(seed) ))) / 2.0
    while not seq.is_integer():
        i -= 1
        seq = (-1.0 + math.sqrt(1.0 + 8.0*(i - len(seed) ))) / 2.0
    seq = int(seq)

    ind_in_seq = start - i
    resolved = (seq + 1) - ind_in_seq - 1 + seq

    return get_seq(seed, resolved)


def part2(data):
    seed, start, length = parse(data)
    start += 100000000000000
    ans = ''
    for i in range(start-1, start + length-1):
        ans += get_seq(seed, i)
    return ans


check(part1, "example.txt", "dceacbed")
run(part1, "input.txt")

check(part2, 'example.txt', "edebcaac")
run(part2, 'input.txt')
