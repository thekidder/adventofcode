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
    return input.strip().split("\n")


def complete(instr):
    for c in instr:
        if isinstance(c, list):
            return False
    return True

def check_all(barcode, instr):
    if complete(instr):
        return check_code(barcode, instr)
    for i,c in enumerate(instr):
        if isinstance(c, list):
            for cand in c:
                if check_all(barcode, instr[:i] + [cand] + instr[i+1:]):
                    return True
            break
    return False


def check_code(barcode, instr):
    repeat = len(barcode) // len(instr) + 1
    test = instr * repeat
    test = test[:len(barcode)]
    for i,c in enumerate(test):
        if barcode[i] == '?':
            continue
        if barcode[i] != c:
            return False
    return True


def get_candidate(c):
    if c == '?':
        return ['r','o','y','g','b','v']
    return c


def min_len(barcode):
    instr = [get_candidate(barcode[0])]

    while not check_all(barcode, instr):
        print(len(instr))
        instr.append(get_candidate(barcode[len(instr)]))
    return len(instr)
    return 0

def part1(data):
    input = parse(data)
    ans = 0
    for x in input:
        ans += min_len(x)
    return ans


def part2(data):
    input = data.strip().replace('\n', '')
    print(input)
    ans = min_len(input)
    return ans


# check(part1, "example.txt", 16)
# run(part1, "input.txt")

check(part2, 'example2.txt', 40)
# run(part2, 'input.txt')
