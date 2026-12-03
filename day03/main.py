#!/usr/bin/env python3

import argparse
import functools
import itertools


class Inf:
    def __lt__(self, other):
        return True

    def __gt__(self, other):
        return False


class Sup:
    def __lt__(self, other):
        return False

    def __gt__(self, other):
        return True


def Max(xs):
    return functools.reduce(max, xs, initial=Inf())


def Min(xs):
    return functools.reduce(min, xs, initial=Sup())


def parse(fh):
    return {
        (x, y)
        for y, row in enumerate(fh)
        for x, col in enumerate(row.strip())
        if col == "#"
    }


def part1(data):
    limit = min(Max(x for x, y in data), Max(y for x, y in data)) + 1

    def square(data, x, y, d):
        return all(
            (
                (x, y + d) in data,
                (x + d, y) in data,
                (x + d, y + d) in data,
            )
        )

    return sum(square(data, x, y, d) for x, y in data for d in range(1, limit))


def part2(data):
    limit = min(Max(x for x, y in data), Max(y for x, y in data)) + 1

    def dist(p, q):
        return abs(p[0] - q[0]) + abs(p[1] - q[1])

    # for every p:
    #   for every d:
    #       find all vectors of length d - should filter these because it's not any vectors
    #           if we're considering (vx, vy) the other candidate vectors are (-vy, vx), (-vx, -vy), (vy, -vx)
    #           assuming (x, y) is our first point, the other three are
    #           - (x + vx, y + vy)
    #           - (x + vx - vy, y + vx + vy)
    #           - (x - vy, y + vx)
    #       starting at p, take 4 steps and see if we stay on the grid and return to p

    found = set()
    for x, y in data:
        for d in range(1, limit + 1):
            for dx in range(d + 1):
                for dy in range(d - dx, d + 1):
                    p0 = (x, y)
                    p1 = (x + dx, y + dy)
                    p2 = (x + dx - dy, y + dx + dy)
                    p3 = (x - dy, y + dx)
                    if p1 in data and p2 in data and p3 in data:
                        found.add(tuple(sorted([p0, p1, p2, p3])))

    return len(found)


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
