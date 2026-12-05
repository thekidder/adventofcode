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
    return input.strip().replace('[','').replace(']','').split()


def adv(ans, x):
    inp = ans
    arrow = x.find('->')
    if arrow != -1:
        prev = x[:arrow]
        next = x[arrow+2:]
        ans = ans.replace(prev, next)
    elif x[0] >= '0' and x[0] <= '9':
        ans += x
    elif x[0] == '*':
        ans = str(int(ans) * int(x[1:]))
    elif x[0] == '/':
        ans = str(int(ans) // int(x[1:]))
    elif x == 'oct':
        ans = oct(int(ans))[2:]
    elif x == 'bksp':
        if len(ans) == 1:
            ans = '0'
        else:
            ans = ans[:-1]
    else:
        print('ERROR')
    ans = str(int(ans))
    if len(ans) > 4:
        return inp
    return ans


def solve(data, maxlen=3):
    buttons = parse(data)
    state = {'0':0}
    final = {0:0}
    while len(state) > 0:
        x,l = state.popitem()
        for b in buttons:
            n = adv(x, b)
            if n != x and (int(n) not in final or (l+1 < final[int(n)] and maxlen is not None)):
                final[int(n)] = l+1
                if maxlen is None or l+1 < maxlen:
                    state[n] = l+1
    return sum(final.keys())


check(solve, "example.txt", 4268)
run(solve, "input.txt")

check(solve, 'example.txt', 35332647, maxlen=None)
run(solve, 'input.txt', maxlen=None)
