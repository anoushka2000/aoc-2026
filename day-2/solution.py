from functools import cache

import numpy as np


@cache
def distance(a: str, b: str):
    waypoints = "roygbv"
    if a == b:
        return 6
    idx_a, idx_b = waypoints.index(a), waypoints.index(b)
    if idx_b > idx_a:
        return idx_b - idx_a
    else:
        return (6 - idx_a) + idx_b


def total_distance(path: str):
    total = distance("r", path[0])
    for idx in range(len(path) - 1):
        total += distance(path[idx], path[idx + 1])
    return total


def rearrange(path: str):
    path_list = list(path)
    new_path = "r"
    total = 0
    while path_list:
        distances = np.array([distance(new_path[-1], p) for p in path_list])
        argmax = np.argmax(distances)
        total += distances.max()
        new_path += path_list.pop(argmax)
    return new_path, total


if __name__ == "__main__":
    print(total_distance("obbvb"))
    print(total_distance("roygbv"))
    print(total_distance("vbgyor"))
    print(total_distance("vvvvvv"))
    print("=" * 12)
    with open("input.txt", "r", encoding="utf-8") as file:
        content = file.read()
        print(f"Part 1: {total_distance(content)}")
    print("=" * 12)
    print(rearrange("vrvbvg"))
    print(rearrange("groovyyoyo"))
    print(rearrange("roygbvroygbvroygbv"))
    print("=" * 12)
    print(f"Part 2: {rearrange(content)}")
    print("=" * 12)
