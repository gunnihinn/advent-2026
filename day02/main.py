#!/usr/bin/env python3

import argparse
import collections
import functools

waypoints = "roygbv"


def distances(waypoints):
    d = {}
    double = waypoints + waypoints
    for i, a in enumerate(waypoints):
        for b in waypoints:
            if a == b:
                d[(a, b)] = len(waypoints)
            elif (a, b) in d:
                d[(a, b)] = min(d[(a, b)], double[i:].index(b))
            else:
                d[(a, b)] = double[i:].index(b)

    return d


def parse(fh):
    return fh.read().strip()


def part1(data):
    count = 0

    d = distances(waypoints)
    cur = waypoints[0]
    for nxt in data:
        count += d[(cur, nxt)]
        cur = nxt

    return count


def part2(data):
    count = 0
    d = distances(waypoints)
    cur = waypoints[0]
    data = list(data)
    while data:
        step = 0
        nxt = None
        for pt in data:
            if d[(cur, pt)] > step:
                step = d[(cur, pt)]
                nxt = pt

        count += step
        data.remove(nxt)
        cur = nxt

    return count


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
