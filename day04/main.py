#!/usr/bin/env python3

import argparse
import sys


def parse(fh):
    return [line.strip() for line in fh]


# say whether a solution of length n is possible
# returning true doesn't mean there is such a solution
def possible(code, n):
    return all(
        len({c for i, c in enumerate(code) if i % n == k and c != "?"}) < 2
        for k in range(n)
    )


# say whether there could exist a solution with char in places i with i = 0 (mod n)
def solves_first_place(code, n, char):
    return all(char == c for i, c in enumerate(code) if i % n == 0 and c != "?")


# calculate the minimal length of a solution
def len_to_solve(code):
    alphabet = {c for c in code if c != "?"}
    if not alphabet or len(code) == 1:
        return 1

    for l in (l for l in range(1, len(code) + 1) if possible(code, l)):
        for char in (c for c in alphabet if solves_first_place(code, l, c)):
            print(f"checking for solutions of length {l} beginning with {char}")
            code_prime = "".join([c for i, c in enumerate(code) if i % l != 0])
            if len_to_solve(code_prime):
                return l

    return 0


def part1(data):
    return sum(len_to_solve(code) for code in data)


def part2(data):
    data = "".join(data)
    sys.setrecursionlimit(max(1000, len(data) + 100))
    return len_to_solve(data)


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
