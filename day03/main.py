#!/usr/bin/env python3

import argparse
import functools


class Inf:
    def __lt__(self, other):
        return True

    def __gt__(self, other):
        return False


def Max(xs):
    return functools.reduce(max, xs, initial=Inf())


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

    # for every p in data:
    #   for every possible vector length d:
    #       find all vectors of length d that could form a square starting at p
    #       if we're considering (vx, vy) the other candidate vectors are (-vy, vx), (-vx, -vy), (vy, -vx)
    #       assuming (x, y) is our first point, the other three are
    #         - (x + vx, y + vy)
    #         - (x + vx - vy, y + vx + vy)
    #         - (x - vy, y + vx)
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
