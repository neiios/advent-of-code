import collections
import re


def parse_button(button):
    if button == "oct":
        return lambda n: int(f"{n:o}")
    if button == "bksp":
        return lambda n: n // 10
    if "->" in button:
        l, r = button.split("->")
        return lambda n: int(str(n).replace(l, r))
    if button[0] == "*":
        k = int(button[1:])
        return lambda n: n * k
    if button[0] == "/":
        k = int(button[1:])
        return lambda n: n // k
    mult = 10 ** len(button)
    add = int(button)
    return lambda n: n * mult + add


def solve1(ops):
    max_depth = 3

    def dfs(num, depth):
        if depth > max_depth:
            return []

        paths = []
        for op in ops:
            res = op(num)
            paths.append(res)
            paths += dfs(res, depth + 1)

        return paths

    return sum(set(dfs(0, 1)))


def solve2(ops):
    visited = {0}
    q = deque([0])

    while q:
        num = q.popleft()
        for op in ops:
            res = op(num)
            if res < 10000 and res not in visited:
                q.append(res)
                visited.add(res)

    return sum(visited)


if __name__ == "__main__":
    buttons = re.findall(r"\[(\S+)\]", "[1->9] [oct] [*9] [3] [0->9] [bksp] [/2] [*8] [7]")
    ops = [parse_button(b) for b in buttons]

    print(solve1(ops))
    print(solve2(ops))
