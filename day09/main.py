#!/usr/bin/env python3

import argparse
import copy

base = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def cost(x, y, tile):
    return base.get(tile, 0) * (1 + y + 1000 * x)


def print_time(board):
    return sum(
        cost(x, y, tile) for y, row in enumerate(board) for x, tile in enumerate(row)
    )


def parse(fh):
    return [list(line.strip()) for line in fh]


assert print_time(parse(["F-7\n", "|#|", "L-J"])) == 50104

L = (-1, 0)
U = (0, -1)
R = (1, 0)
D = (0, 1)


# say whether tile can be above another tile
def fits_up(tile, strict=False):
    return (not strict and tile == ".") or tile == "|" or tile == "F" or tile == "7"


def fits_down(tile, strict=False):
    return (not strict and tile == ".") or tile == "|" or tile == "L" or tile == "J"


def fits_left(tile, strict=False):
    return (not strict and tile == ".") or tile == "-" or tile == "F" or tile == "L"


def fits_right(tile, strict=False):
    return (not strict and tile == ".") or tile == "-" or tile == "7" or tile == "J"


def is_open(board, pos, direction):
    tile = at(board, pos, direction)
    if tile is None:
        return False
    elif tile == ".":
        return True
    elif direction == L:
        return tile == "-" or tile == "F" or tile == "L"
    elif direction == U:
        return tile == "|" or tile == "F" or tile == "7"
    elif direction == R:
        return tile == "-" or tile == "7" or tile == "J"
    elif direction == D:
        return tile == "|" or tile == "L" or tile == "J"


def at(board, pos, direction):
    x, y = pos
    z, w = direction
    try:
        u, v = x + z, y + w
        if u < 0 or v < 0:
            return None
        return board[y + w][x + z]
    except IndexError:
        return None


def fits(board, pos, piece):
    u = at(board, pos, U) or "#"
    d = at(board, pos, D) or "#"
    l = at(board, pos, L) or "#"
    r = at(board, pos, R) or "#"

    if piece == "|":
        return (
            fits_up(u)
            and fits_down(d)
            and not fits_left(l, True)
            and not fits_right(r, True)
        )
    elif piece == "-":
        return (
            fits_left(l)
            and fits_right(r)
            and not fits_up(u, True)
            and not fits_down(d, True)
        )
    elif piece == "F":
        return (
            fits_right(r)
            and fits_down(d)
            and not fits_up(u, True)
            and not fits_left(l, True)
        )
    elif piece == "L":
        return (
            fits_up(u)
            and fits_right(r)
            and not fits_left(l, True)
            and not fits_down(d, True)
        )
    elif piece == "J":
        return (
            fits_left(l)
            and fits_up(u)
            and not fits_down(d, True)
            and not fits_right(r, True)
        )
    elif piece == "7":
        return (
            fits_left(l)
            and fits_down(d)
            and not fits_right(r, True)
            and not fits_up(u, True)
        )


connections = {
    tuple(sorted((U, D))): "|",
    tuple(sorted((L, R))): "-",
    tuple(sorted((D, R))): "F",
    tuple(sorted((D, L))): "7",
    tuple(sorted((U, R))): "L",
    tuple(sorted((U, L))): "J",
}


def solve(board):
    changed = 0

    for y, row in enumerate(board):
        for x, tile in enumerate(row):
            if tile != ".":
                continue

            options = [
                o for o in ("-", "|", "F", "J", "L", "7") if fits(board, (x, y), o)
            ]
            if len(options) == 1:
                t = options[0]
                board[y][x] = t
                changed += 1

    return changed


def part1(data):
    while solve(data):
        pass

    return print_time(data)


def part2(data):
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("filename")
    args = parser.parse_args()

    with open(args.filename) as fh:
        data = parse(fh)

    p1 = part1(copy.deepcopy(data))
    print(f"part1: {p1}")

    p2 = part2(copy.deepcopy(data))
    print(f"part2: {p2}")
