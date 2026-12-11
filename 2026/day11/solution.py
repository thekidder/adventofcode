import bisect

from helpers import *


def parse(input):
    return input.strip().split("\n")


def part1(data):
    input = parse(data)
    acc = 2026
    for i in input:
        i = i[6:]
        i = i.split(' if ')
        if len(i) == 1 or eval(i[1]):
            acc = eval(i[0])
    return acc


def insert_interval(intervals, interval):
    if len(interval) == 0:
        return
    pos = bisect.bisect_left(intervals, interval)
    if pos >= len(intervals):
        intervals.append(interval)
        return
    vmin, vmax = intervals[pos]
    if interval[1] >= vmin and interval[0] <= vmax:
        vmin = min(vmin, interval[0])
        vmax = max(vmax, interval[1])
        intervals[pos] = [vmin, vmax]
        return
    intervals.insert(pos, interval)


def do_not(cond):
    if cond is True:
        return False
    if cond is False:
        return True
    if cond[0] == '>':
        return ('<=', cond[1])
    if cond[0] == '<':
        return ('>=', cond[1])
    if cond[0] == '>=':
        return ('<', cond[1])
    if cond[0] == '<=':
        return ('>', cond[1])


def bisect_interval(interval, transform, cond):
    if transform is not None:
        interval = sorted([transform(interval[0]), transform(interval[1])])

    if cond is True:
        return interval
    if cond is False:
        return []
    op, c = cond
    if op == '>':
        if c >= interval[1]:
            return []
        return [max(c+1,interval[0]),interval[1]]
    if op == '>=':
        if c > interval[1]:
            return []
        return [max(interval[0],c),interval[1]]
    if op == '<':
        if c <= interval[0]:
            return []
        return [interval[0], min(c-1,interval[1])]
    if op == '<=':
        if c < interval[0]:
            return []
        return [interval[0], min(c, interval[1])]


def part2(data):
    def reverse_add(acc, x):
        return acc - x
    def reverse_sub(acc, x):
        return x - acc

    input = parse(data)
    intervals = [[2026,2026]]

    for step, i in enumerate(reversed(input)):
        i = i[6:]
        i = i.split(' if ')
        if len(i) > 1:
            cond = (i[1][4], int(i[1][6:]))
        else:
            cond = True
        if '+' in i[0]:
            _,x = i[0].split(' + ')
            apply = functools.partial(reverse_add, x=int(x))
        else:
            x,_ = i[0].split(' - ')
            apply = functools.partial(reverse_sub, x=int(x))

        next_intervals = []
        for interval in intervals:
            insert_interval(next_intervals, bisect_interval(interval, None, do_not(cond)))
            insert_interval(next_intervals, bisect_interval(interval, apply, cond))
        intervals = next_intervals
        if len(intervals) == 1:
            continue
        for i in range(len(intervals)-2, -1, -1):
            if intervals[i][1] + 1 == intervals[i+1][0]:
                intervals[i][1] = intervals[i+1][1]
                del intervals[i+1]

        print(step, len(intervals))

    ans = 0
    for i in intervals:
        ans += (i[1] - i[0] + 1)
    return ans


check(part1, "example.txt", 3545)
run(part1, "input.txt")

check(part2, 'example.txt', 40)
run(part2, 'input.txt')
