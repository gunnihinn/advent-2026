#!/usr/bin/env python3

import argparse
import copy
import functools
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


def ev(ops, initial=0):
    return functools.reduce(
        lambda a, op: op(a),
        ops,
        initial=initial,
    )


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
    ns = set()
    for k in range(4):
        ns.update(map(ev, itertools.product(data, repeat=k)))

    return sum(ns)


def part2(data):
    ns = {0}
    nxt = set()
    k = 1
    while ns != nxt:
        print(f"k={k}, len(ns)={len(ns)}")
        nxt = copy.copy(ns)
        ns.update(n for n in map(ev, itertools.product(data, repeat=k)) if n < 10000)
        k += 1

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
