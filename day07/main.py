#!/usr/bin/env python3

import argparse


class pt:
    def __init__(self, x, y):
        self.xy = (int(x), int(y))

    def __add__(self, other):
        sx, sy = self.xy
        ox, oy = other.xy
        return pt(sx + ox, sy + oy)

    def __neg__(self):
        sx, sy = self.xy
        return pt(-sx, -sy)

    def __truediv__(self, n):
        sx, sy = self.xy
        return pt(sx // n, sy // n)

    def __str__(self):
        return f"{self.xy[0]},{self.xy[1]}"


def mk_at(name, p):
    def a(data):
        print(f"{name}: at {p}")
        return p

    return a


def mk_between(name, p, q):
    def b(data):
        print(f"{name}: between {p} and {q}")
        return (data[p](data) + data[q](data)) / 2

    return b


def mk_from(name, p, shift):
    def f(data):
        print(f"{name}: {shift} from {p}")
        return data[p](data) + shift

    return f


def parse(fh):
    data = {}
    for line in fh:
        parts = line.strip().split()
        name = parts[0]
        assert parts[1] == "is"
        if parts[2] == "at":
            x, y = parts[3].split(",")
            data[name] = mk_at(name, pt(x, y))
        elif parts[2] == "between":
            a = parts[3]
            assert parts[4] == "and"
            b = parts[5]
            data[name] = mk_between(name, a, b)
        else:
            assert parts[3] == "from", f"expected from, got {parts[3]} in {parts}"
            x, y = parts[2].replace("+", "").split(",")
            p = pt(x, y)
            _from = parts[4]
            data[name] = mk_from(name, _from, p)
            # data[_from] = mk_from(_from, name, -p)

    return data


def part1(data):
    return data["SHOVEL"](data)


def part2(data):
    return data["X"](data)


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
