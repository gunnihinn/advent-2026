#!/usr/bin/env python3

import argparse
import itertools


def solve_between(A, B, C):
    if sum(x is None for x in [A, B, C]) != 1:
        raise Exception(f"Too many inputs are unknown: A={A}, B={B}, C={C}")

    if A is None:
        return (B + C) / 2
    if B is None:
        return A * 2 - C
    if C is None:
        return A * 2 - B


def solve_from(P, A, B):
    assert P is not None
    if A is None:
        return B + P
    return A - P


class pt:
    def __init__(self, x, y):
        self.xy = (int(x), int(y))

    def __add__(self, other):
        sx, sy = self.xy
        ox, oy = other.xy
        return pt(sx + ox, sy + oy)

    def __sub__(self, other):
        sx, sy = self.xy
        ox, oy = other.xy
        return pt(sx - ox, sy - oy)

    def __mul__(self, n):
        sx, sy = self.xy
        return pt(n * sx, n * sy)

    def __neg__(self):
        sx, sy = self.xy
        return pt(-sx, -sy)

    def __truediv__(self, n):
        sx, sy = self.xy
        return pt(sx // n, sy // n)

    def __str__(self):
        return f"{self.xy[0]},{self.xy[1]}"

    def __repr__(self):
        return f"{self.xy[0]},{self.xy[1]}"


def parse(fh):
    known = {}
    between = []
    _from = []
    eq = []
    for line in fh:
        parts = line.strip().split()
        name = parts[0]
        assert parts[1] == "is"
        if parts[2] == "at":
            x, y = parts[3].split(",")
            known[name] = pt(x, y)
        elif parts[2] == "between":
            a = parts[3]
            assert parts[4] == "and"
            b = parts[5]
            between.append((name, a, b))
        else:
            assert parts[3] == "from", f"expected from, got {parts[3]} in {parts}"
            x, y = parts[2].replace("+", "").split(",")
            p = pt(x, y)
            _from.append((p, name, parts[4]))

    for l, m in itertools.combinations(between, 2):
        # A -> B -> C and X -> Y -> Z
        b, a, c = l
        y, x, z = m
        if (a == x and c == z) or (a == z and c == x):
            eq.append((b, y))
        elif a == x and b == y:
            eq.append((c, z))
        elif a == z and b == y:
            eq.append((c, x))
        elif b == y and c == x:
            eq.append((a, z))
        elif b == y and c == z:
            eq.append((a, x))

    old = 0
    while len(known) != old:
        old = len(known)
        known = step(known, between, _from, eq)

    return known


def step(known, between, _from, eq):
    for p, a, b in _from:
        va = known.get(a, None)
        vb = known.get(b, None)
        if sum(x is None for x in [va, vb]) != 1:
            continue
        elif va is None:
            known[a] = solve_from(p, va, vb)
        elif vb is None:
            known[b] = solve_from(p, va, vb)

    for a, b, c in between:
        va = known.get(a, None)
        vb = known.get(b, None)
        vc = known.get(c, None)
        if sum(x is None for x in [va, vb, vc]) != 1:
            continue
        elif va is None:
            known[a] = solve_between(va, vb, vc)
        elif vb is None:
            known[b] = solve_between(va, vb, vc)
        elif vc is None:
            known[c] = solve_between(va, vb, vc)

    for a, b in eq:
        va = known.get(a, None)
        vb = known.get(b, None)
        if sum(x is None for x in [va, vb]) != 1:
            continue
        elif va is None:
            known[a] = vb
        elif vb is None:
            known[b] = va

    return known


def part1(data):
    return data["SHOVEL"]


def p(data, k):
    print(f"{k}={data[k]}")


def part2(data):
    for k, v in data.items():
        print(f"{k} is at {v}")
    return data["X"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("filename")
    args = parser.parse_args()

    with open(args.filename) as fh:
        data = parse(fh)

    p1 = part1(data)
    print(f"part1: {p1}")

    p2 = part2(data)
    print(f"part2: {p2}")
