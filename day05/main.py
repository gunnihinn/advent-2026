#!/usr/bin/env python3

import argparse
import itertools


def mk_app(a):
    return lambda n: 10 * n + a


def octal(n):
    return int(oct(n)[2:])


def mk_replace(a, b):
    return lambda n: int("".join([k if k != str(a) else str(b) for k in str(n)]))


def mk_mul(a):
    return lambda n: n * a


def mk_div(a):
    return lambda n: n // a


def bksp(n):
    return n // 10


def parse(fh):
    ops = []
    for op in fh.read().strip().split(" "):
        if op == "[oct]":
            ops.append(octal)
        elif op == "[bksp]":
            ops.append(bksp)
        elif "->" in op:
            ops.append(mk_replace(int(op[1]), int(op[-2])))
        elif "*" in op:
            ops.append(mk_mul(int(op[2])))
        elif "/" in op:
            ops.append(mk_div(int(op[2])))
        else:
            ops.append(mk_app(int(op[1])))

    return ops


def part1(data):
    ns = {0}
    for k in range(3):
        for n, op in itertools.product(ns, data):
            ns.add(op(n))

    return sum(ns)


def part2(data):
    ns = {0}
    prev = 0
    while len(ns) != prev:
        prev = len(ns)
        for n, op in itertools.product(ns, data):
            m = op(n)
            if m < 10000:
                ns.add(op(n))

    return sum(ns)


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
