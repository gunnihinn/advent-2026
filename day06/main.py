#!/usr/bin/env python3

import argparse
import collections
import itertools


def parse(fh):
    conns = collections.defaultdict(set)
    for line in fh:
        a, bs = line.strip().split("-")
        for b in bs.split(","):
            conns[int(a)].add(int(b))
            conns[int(b)].add(int(a))

    return conns


def middle(data):
    interior = {k: vs for k, vs in data.items() if len(vs) == 4}
    if len(interior) == 1:
        return list(interior.keys())[0]

    points = set(interior.keys())
    interior = {k: vs & points for k, vs in interior.items() if k in points}

    return middle(interior)


def part1(data):
    return middle(data)


def label_edges(data, coords, cur, pos, dirs):
    nxt = min(sorted(k for k in data[cur] if len(data[k]) < 4 and k not in coords))
    d = next(dirs)
    while True:
        pos = (pos[0] + d[0], pos[1] + d[1])
        coords[nxt] = pos
        if len(data[nxt]) == 2:
            d = next(dirs)

        options = sorted(k for k in data[nxt] if len(data[k]) < 4 and k not in coords)
        if not options:
            break
        assert len(options) == 1, (
            f"cur={cur}, pos={pos}, options={options}, coords={coords}"
        )
        nxt = min(options)

    return nxt, pos


def part2(data):
    dirs = itertools.cycle(((1, 0), (0, 1), (-1, 0), (0, -1)))

    # start of labeling:
    # find a corner and set it to (0,0)
    # calculate the boundary elements
    # pick the next element from the neighbords of the corner

    cur = min(k for k, vs in data.items() if len(vs) == 2)
    pos = (0, 0)
    coords = {cur: pos}
    goal = len(data)

    while len(coords) < goal:
        cur, pos = label_edges(data, coords, cur, pos, dirs)

        options = [v for v in data[cur] if v not in coords]
        if not options:
            break
        assert len(options) == 1, f"cur={cur}, pos={pos}, options={options}"
        cur = min(options)
        pos = (pos[0] + 1, pos[1])
        coords[cur] = pos

        interior = {k: vs for k, vs in data.items() if len(vs) == 4}
        points = set(interior.keys())
        interior = {k: vs & points for k, vs in interior.items() if k in points}
        data = interior

    # swap coordinates if needed
    if abs(coords[1][1] - coords[3][1]) != 35 - 30:
        coords = {k : (xy[1], xy[0]) for k, xy in coords.items()}
    assert abs(coords[1][1] - coords[3][1]) == 35 - 30

    # flip first coords if needed
    if coords[1][0] - coords[2][0] != 47 - 29:
        print(f"1: {coords[1]}, 2: {coords[2]}")
        max_x = max(x for x, _ in coords.values())
        coords = {k : (max_x - x, y) for k, (x, y) in coords.items()}
    assert coords[1][0] - coords[2][0] == 47 - 29, f"1: {coords[1]}, 2: {coords[2]}"

    # flip second coords if needed
    if coords[2][1] - coords[1][1] != 59 - 30:
        max_y = max(y for _, y in coords.values())
        coords = {k : (x, max_y - y) for k, (x, y) in coords.items()}
    assert coords[2][1] - coords[1][1] == 59 - 30

    # check orientation
    x1, y1 = coords[1]
    x2, y2 = coords[2]
    x3, y3 = coords[3]
    assert (x2 - x1, y2 - y1) == (29 - 47, 59 - 30)
    assert (x3 - x1, y3 - y1) == (56 - 47, 35 - 30)
    assert (x3 - x2, y3 - y2) == (56 - 29, 35 - 59)

    # translate
    dx, dy = (47 - coords[1][0], 30 - coords[1][1])
    coords = {k: (x + dx, y + dy) for k, (x, y) in coords.items()}
    assert coords[1] == (47, 30), f"{coords[1]}"
    assert coords[2] == (29, 59), f"{coords[2]}"
    assert coords[3] == (56, 35), f"{coords[3]}"

    return coords[2026]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("filename")
    parser.add_argument("--id", type=int)
    args = parser.parse_args()

    with open(args.filename) as fh:
        data = parse(fh)

    p1 = part1(data)
    p2 = part2(data)

    if args.id:
        edges = sorted(v for v in data[args.id] if len(data[v]) != 4)
        print(f"{args.id} -> {edges}")

    print(f"part1: {p1}")
    print(f"part2: {p2}")
