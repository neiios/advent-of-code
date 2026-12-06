import collections
import math

TRANSFORMS = [
    lambda x, y: (x, y),
    lambda x, y: (x, -y),
    lambda x, y: (-x, y),
    lambda x, y: (-x, -y),
    lambda x, y: (y, x),
    lambda x, y: (y, -x),
    lambda x, y: (-y, x),
    lambda x, y: (-y, -x),
]

def parse(lines):
    adj = collections.defaultdict(list)
    for line in lines:
        left, right = line.split("-")
        node = int(left)
        for n in right.split(","):
            nb = int(n)
            adj[node].append(nb)
            adj[nb].append(node)
    return adj

def solve1(adj):
    best_ecc = math.inf
    best_node = None

    for start in adj:
        visited = {start}
        queue = collections.deque([(start, 0)])
        while queue:
            u, dist = queue.popleft()
            for v in adj[u]:
                if v not in visited:
                    visited.add(v)
                    queue.append((v, dist + 1))

        if dist < best_ecc:
            best_ecc = dist
            best_node = start

    return best_node

def build_coords(adj):
    start = next(node for node in adj if len(adj[node]) == 2)
    cur = start
    coords = {cur: (0, 0)}

    while True:
        for nb in adj[cur]:
            if len(adj[nb]) <= 3 and nb not in coords:
                coords[nb] = (len(coords), 0)
                cur = nb
                break

        if len(adj[cur]) == 2:
            break

    def count_neighbors(c):
        return sum(n in coords for n in adj[c])

    N = len(coords)
    for y in range(1, N):
        cur = start
        for x in range(N):
            candidates = [n for n in adj[cur] if n not in coords]
            nxt = max(candidates, key=count_neighbors)
            if x == 0:
                start = nxt
            coords[nxt] = (x, y)
            cur = nxt

    return coords

def find_coordinates(coords, targets, query):
    anchor_id = list(targets)[0]
    anchor_target_x, anchor_target_y = targets[anchor_id]
    ax, ay = coords[anchor_id]

    for transform in TRANSFORMS:
        tx, ty = transform(ax, ay)
        dx = anchor_target_x - tx
        dy = anchor_target_y - ty

        matched = True
        for node, (target_x, target_y) in targets.items():
            x, y = coords[node]
            nx, ny = transform(x, y)
            if nx + dx != target_x or ny + dy != target_y:
                matched = False
                break

        if matched:
            x, y = coords[query]
            qx, qy = transform(x, y)
            return qx + dx, qy + dy

def solve2(adj, targets, query):
    coords = build_coords(adj)
    return find_coordinates(coords, targets, query)

def solve2_alt(adj):
    coords = build_coords(adj)

    n = math.isqrt(len(coords))
    grid = [[0] * n for _ in range(n)]
    for node, (x, y) in coords.items():
        grid[y][x] = node

    for row in grid:
        print("  ".join(f"{num:4d}" for num in row))

if __name__ == "__main__":
    lines = open("day6.input").read().splitlines()
    adj = parse(lines)

    print(solve1(adj))

    targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    print(solve2(adj, targets, 2026))

