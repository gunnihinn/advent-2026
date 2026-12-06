#!/usr/bin/env python3

import argparse
import collections


def parse(fh):
    conns = collections.defaultdict(set)
    for line in fh:
        a, bs = line.strip().split("-")
        for b in bs.split(","):
            conns[a].add(b)
            conns[b].add(a)

    return [(k, vs) for k, vs in conns.items()]


def middle(data):
    crosses = [(k, vs) for k, vs in data if len(vs) == 4]
    if len(crosses) == 1:
        return crosses[0]

    points = {k for k, _ in crosses}
    crosses = [(k, vs & points) for k, vs in crosses if k in points]

    return middle(crosses)


def part1(data):
    return middle(data)[0]


def part2(data):
    return 0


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
