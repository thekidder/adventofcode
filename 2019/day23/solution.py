from collections import defaultdict, Counter

from doctest import OutputChecker
import functools
import itertools
import math
import re
import sys

from helpers import *
from intcode import *

# regex example
# pattern = re.compile('(\d+),(\d+) -> (\d+),(\d+)')
# m = line_pattern.match(line)
# x = int(m.group(1)) # 0 is the entire capture group


def part1(data):
    computers = []
    for i in range(50):
        computers.append({
            'memory': parse(data),
            'cnt': 0,
            'input_queue': [i],
            'output_queue': [],
        })

    while True:
        for i in range(50):
            def get_input():
                while True:
                    if len(computers[i]['input_queue']) > 0:
                        input = computers[i]['input_queue'].pop(0)
                        print(f'input packet {input} to computer {i}')
                        yield input
                    else:
                        # print(f'return sentinel packet -1 for computer {i}')
                        yield -1
            # print(f'running computer {i}')
            computers[i]['cnt'], out = next(run(computers[i]['memory'], computers[i]['cnt'], get_input(), False))
            if out is not None:
                computers[i]['output_queue'].append(out)
                if len(computers[i]['output_queue']) == 3:
                    packet = computers[i]['output_queue']
                    computers[i]['output_queue'] = []
                    if packet[0] == 255:
                        return packet[2]
                    print(f'send packet {packet[1]} {packet[2]} from computer {i} to computer {packet[0]}')
                    computers[packet[0]]['input_queue'].extend(packet[1:])


def part2(data):
    input = parse(data)
    print(input)
    ans = 0
    return ans


exec(part1, 'input.txt')

# check(part2, 'example.txt', 1)
# exec(part2, 'input.txt')
