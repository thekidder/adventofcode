from helpers import *


def parse(input):
    return input.strip().split("\n")


def check_all(barcode, instr):
    stack = [instr]

    while len(stack) > 0:
        instr = stack.pop()

        first_unknown = instr.find("?")
        if first_unknown == -1:
            if check_code(barcode, instr):
                return True
            else:
                continue
        colors = "roygbv"
        for col in colors:
            prefix = instr[:first_unknown] + col
            prefix = prefix.ljust(len(instr), "?")
            if not check_code(barcode, instr):
                continue
            stack.append(instr[:first_unknown] + col + instr[first_unknown + 1 :])
    return False


def check_code(barcode, instr):
    repeat = len(barcode) // len(instr) + 1
    test = instr * repeat
    test = test[: len(barcode)]
    for i, c in enumerate(test):
        if barcode[i] == "?" or c == "?":
            continue
        if barcode[i] != c:
            return False
    return True


def min_len(barcode):
    instr = barcode[0]

    while not check_all(barcode, instr):
        instr += barcode[len(instr)]
    return len(instr)
    return 0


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
