import re
import sympy

from helpers import *

symbol_pattern = re.compile('([A-Z]+)')

def parse(input):
    return [x.split(' is ') for x in input.strip().split("\n")]


def parse_coord(eq):
    return tuple(map(int, eq.split(',')))


def realize(eq, realized):
    symbol, eq = eq
    if eq.startswith('at '):
        eq = eq[3:]
        if eq[0] >= '0' and eq[0] <= '9':
            return symbol, parse_coord(eq)
    elif eq.startswith(('+', '-')):
        offset, dest = eq.split(' from ')
        offset = parse_coord(offset)
        if dest in realized:
            return symbol, vadd(offset, realized[dest])
    elif eq.startswith('between '):
        src, dest = eq[8:].split(' and ')
        if src in realized and dest in realized:
            x = vadd(realized[src], realized[dest])
            return symbol, (int(x[0] * 0.5), int(x[1] * 0.5))
        if symbol in realized and dest in realized:
            x = vsub(realized[symbol], realized[dest])
            return symbol, vadd(x, realized[symbol])
        if symbol in realized and src in realized:
            x = vsub(realized[symbol], realized[src])
            return symbol, vadd(x, realized[symbol])


    else:
        print('ERROR')
    return None, None

def part1(data):
    input = parse(data)
    realized = {}
    while 'SHOVEL' not in realized:
        for i in range(len(input) - 1, -1, -1):
            sym, x = realize(input[i], realized)
            if x is not None:
                print(sym, x)
                realized[sym] = x
                del input[i]

    return f"{realized['X'][0]},{realized['X'][1]}"


def part2(data):
    raw = data.strip().split("\n")
    input = parse(data)
    symbols = {}
    for eq in raw:
        for next_symbol in symbol_pattern.findall(eq):
            if next_symbol not in symbols:
                symbols[next_symbol+"x"] = sympy.Symbol(next_symbol+"x")
                symbols[next_symbol+"y"] = sympy.Symbol(next_symbol+"y")

    eqs = []
    for eq in input:
        sym, eq = eq
        if eq.startswith('at '):
            eq = eq[3:]
            eqs.append(sympy.Eq(symbols[sym+"x"], parse_coord(eq)[0]))
            eqs.append(sympy.Eq(symbols[sym+"y"], parse_coord(eq)[1]))
        elif eq.startswith(('+', '-')):
            offset, dest = eq.split(' from ')
            offset = parse_coord(offset)
            eqs.append(sympy.Eq(symbols[sym+"x"], symbols[dest+"x"] + offset[0]))
            eqs.append(sympy.Eq(symbols[sym+"y"], symbols[dest+"y"] + offset[1]))
        elif eq.startswith('between '):
            src, dest = eq[8:].split(' and ')
            eqs.append(sympy.Eq((symbols[src+"x"] + symbols[dest+"x"]) / 2, symbols[sym+"x"]))
            eqs.append(sympy.Eq((symbols[src+"y"] + symbols[dest+"y"]) / 2, symbols[sym+"y"]))
    ans = sympy.solve(eqs, list(symbols.values()), check=False,dict=True)[0]
    return f"{int(ans[symbols['Xx']])},{int(ans[symbols['Xy']]))}"


# check(part1, "example.txt", "10185,13797")
# run(part1, "input.txt")

# run(part2, 'example.txt')
run(part2, 'input.txt')
