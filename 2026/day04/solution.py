from helpers import *


def parse(input):
    return input.strip().split("\n")


def consistent(barcode, l):
    groups = [barcode[i:i+l] for i in range(0, len(barcode), l)]
    return not any(len({g[i] for g in groups if i < len(g)} - {"?"}) > 1 for i in range(l))


def min_len(barcode):
    return next(i for i in range(1, len(barcode)+1) if consistent(barcode, i))


def part1(data):
    input = parse(data)
    ans = 0
    for x in input:
        ans += min_len(x)
    return ans


def part2(data):
    input = data.strip().replace("\n", "")
    ans = min_len(input)
    return ans


check(part1, "example.txt", 16)
run(part1, "input.txt")

check(part2, "example2.txt", 16)
run(part2, "input.txt")
