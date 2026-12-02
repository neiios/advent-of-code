from itertools import cycle
from collections import Counter


def solve_part1(program):
    loop = cycle("roygbv")
    i = 0
    dist = 0
    acc = 0

    for w in loop:
        if len(program) == i:
            return acc

        if dist == 0 or w != program[i]:
            dist += 1
        else:
            acc += dist
            dist = 1
            i += 1


# 1. same w type is always best, use if available
# 2. then use farthest available w type

# cycle: roygbvroygbvroygbvroygbvroygbvroygbv
# program: roygbvroygbv -> rrvvbbggyyoo


def solve_part2(program):
    counts = Counter(program)

    acc = 0
    step = 6
    for w in "rvbgyo":
        if counts[w]:
            acc += step + (counts[w] - 1) * 6
            step = 5
        else:
            step -= 1

    # return len(program) * 6 - 5 # lol
    return acc

if __name__ == "__main__":
    f = open("day2.input")
    program = list(f.read().strip())

    part1 = solve_part1(program)
    part2 = solve_part2(program)

    print(part1, part2)


# POS = {c: i for i, c in enumerate("roygbv")} # alt: modulos?
