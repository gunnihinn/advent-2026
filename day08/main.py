#!/usr/bin/env python3

import argparse
import collections
import functools
import operator


def parse(fh):
    lines = fh.read().split("\n")
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1])
    length = int(lines[2].split(": ")[1])
    return (seed, start, length)


def part1(data):
    seed, start, length = data

    step = 1
    while len(seed) < start + length:
        seed += "".join(reversed(seed[step - 1 : step - 1 + step]))
        step += 1

    return seed[start - 1 : start - 1 + length]


def limit(n):
    k = 1
    while k * (k + 1) < 2 * n:
        k += 1

    return k


def char_at(seed, n):
    if n < len(seed):
        return seed[n]

    k = limit(n - len(seed) + 1)
    i = len(seed) + k * (k + 1) // 2 - n - 1 + k - 1

    return char_at(seed, i)


def part2(data):
    seed, start, length = data
    start += 100_000_000_000_000

    return "".join(char_at(seed, n) for n in range(start - 1, start - 1 + length))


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
