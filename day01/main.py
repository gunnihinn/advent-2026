#!/usr/bin/env python3

import argparse
import collections
import functools
import operator


def parse(fh):
    return [int(line) for line in fh]


def most_common(data, n=3, reverse=True):
    c = collections.Counter(data)
    return [k for k, v in sorted(c.items(), key=lambda kv: kv[1], reverse=reverse)][0:n]


def part1(data):
    return functools.reduce(operator.mul, most_common(data), 1)


def part2(data):
    return functools.reduce(operator.mul, most_common(data, reverse=False), 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("filename")
    args = parser.parse_args()

    with open(args.filename) as fh:
        data = parse(fh)

    p1 = part1(data)
    p2 = part2(data)

    print(f"part1: {p1}")
    print(f"part2: {p2}")
