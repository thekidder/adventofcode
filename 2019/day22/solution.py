from helpers import *

def parse(input):
    return list(filter(lambda x: len(x), input.split("\n")))


def part1(data, pos=None, size=10, deck=None):
    if deck is None:
        deck = list(range(size))
    input = parse(data)
    for ins in input:
        if ins.startswith("deal with increment"):
            new_deck = [0] * size
            incr = int(ins.split(" ")[-1])
            next_pos = 0
            for v in deck:
                new_deck[next_pos] = v
                next_pos = (next_pos + incr) % size
            deck = new_deck
        elif ins.startswith("cut"):
            amt = int(ins.split(" ")[-1])
            deck = deck[amt:] + deck[:amt]
        elif ins == "deal into new stack":
            deck = list(reversed(deck))
        else:
            print(f"ERROR instruction {ins}")
    if pos is None:
        return deck
    for i, v in enumerate(deck):
        if v == pos:
            return i


def part2(data, pos=2020, size=10, iter=1):
    input = parse(data)
    total_intercept = 0
    total_mult = 1
    for ins in reversed(input):
        intercept = 0
        mult = 1
        # prev = pos
        if ins.startswith("deal with increment"):
            incr = int(ins.split(" ")[-1])
            # pos = (pos * incr) % size
            mult = incr
        elif ins.startswith("cut"):
            amt = int(ins.split(" ")[-1])
            if amt < 0:
                intercept = -amt
            else:
                intercept = size - amt
            # pos = (pos + amt) % size
        elif ins == "deal into new stack":
            intercept = size - 1
            mult = -1
            # pos = (pos * - 1 + size - 1) % size
        else:
            print(f"ERROR instruction {ins}")
        total_intercept += (total_mult * intercept)
        total_mult *= mult
        total_intercept = total_intercept % size
        total_mult = total_mult % size
    initial_mult = total_mult
    repeated_mult = pow(initial_mult, iter, size)
    if initial_mult == 1:
        repeated_intercept = total_intercept * iter
    else:
        repeated_intercept = (
            total_intercept
            * (repeated_mult - 1)
            * pow(initial_mult - 1, -1, size)
        )

    total_mult = repeated_mult
    total_intercept = repeated_intercept % size

    return (
        (pos - total_intercept)
        * pow(total_mult, -1, size)
    ) % size    # return (total_mult * pos + total_intercept) % (size)


# check(part1, "example1.txt", [0, 3, 6, 9, 2, 5, 8, 1, 4, 7], size=10)
# check(part1, "example2.txt", [3, 0, 7, 4, 1, 8, 5, 2, 9, 6], size=10)
# check(part1, "example3.txt", [6, 3, 0, 7, 4, 1, 8, 5, 2, 9], size=10)
# check(part1, "example4.txt", [9, 2, 5, 8, 1, 4, 7, 0, 3, 6], size=10)
# check(part1, "example4.txt", 3, size=10, pos=8)
exec(part1, "input.txt", pos=2019, size=10007)
exec(part2, "input.txt", pos=2020, size=119315717514047, iter=101741582076661)
