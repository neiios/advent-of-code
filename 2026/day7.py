import collections
from lib import rref


def parse(lines):
    locations = collections.defaultdict(list)
    for line in lines:
        match line.split():
            case [loc, "is", "at", coords]:
                x, y = map(int, coords.split(","))
                locations[loc].append(("at", x, y))
            case [loc, "is", offset, "from", other]:
                ox, oy = map(int, offset.split(","))
                locations[loc].append(("from", ox, oy, other))
            case [loc, "is", "between", a, "and", b]:
                locations[loc].append(("between", a, b))
            case _:
                raise ValueError(f"invalid line: {line}")
    return locations


def solve1(locations) -> tuple[int, int]:
    def dfs(cur):
        match locations[cur][0]:
            case ("at", x, y):
                return x, y
            case ("from", ox, oy, fr):
                x, y = dfs(fr)
                return x + ox, y + oy
            case ("between", a, b):
                x1, y1 = dfs(a)
                x2, y2 = dfs(b)
                return (x1 + x2) // 2, (y1 + y2) // 2

    return dfs("SHOVEL")

def solve2(locations) -> tuple[int, int]:
    variables = {}
    i = 0
    for k, rules in locations.items():
        if k not in variables:
            variables[k] = i
            i += 1

        for rule in rules:
            match rule:
                case ("from", _, _, fr):
                    if fr not in variables:
                        variables[fr] = i
                        i += 1
                case ("between", loc1, loc2):
                    if loc1 not in variables:
                        variables[loc1] = i
                        i += 1
                    if loc2 not in variables:
                        variables[loc2] = i
                        i += 1

    n = len(variables)
    matrix = []
    for v, rules in locations.items():
        v_index = variables[v]
        for rule in rules:
            row = [0] * (n + 2)
            match rule:
                case ("at", x, y):
                    row[v_index] = 1
                    row[-2] = x
                    row[-1] = y
                case ("from", ox, oy, fr):
                    row[v_index] = 1
                    row[variables[fr]] = -1
                    row[-2] = ox
                    row[-1] = oy
                case ("between", loc1, loc2):
                    row[v_index] = 2
                    row[variables[loc1]] = -1
                    row[variables[loc2]] = -1
            matrix.append(row)

    reduced = rref(matrix, n)

    solved = {}
    for row in reduced:
        nonzero = [c for c in range(n) if row[c] != 0]
        if len(nonzero) == 1:
            col = nonzero[0]
            solved[col] = round(row[-2]), round(row[-1])

    return solved[variables["X"]]


if __name__ == "__main__":
    lines = open("day7.example.input").read().splitlines()
    print(solve1(parse(lines)))

    lines = open("day7.input").read().splitlines()
    print(solve1(parse(lines)))
    print(solve2(parse(lines)))

