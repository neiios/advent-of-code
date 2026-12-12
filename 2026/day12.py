from pathlib import Path
import re
from collections import deque
import heapq
import math

def parse(file):
    room_strs = Path(file).read_text().strip().split("\n\n\n")
    rooms = {}
    for rs in room_strs:
        parts = rs.split("\n\n")
        name = re.findall(r"\"(\S+)\"", parts[0])[0]
        rooms[name] = (parts[1].split("\n"), parts[2].split("\n"))
    return rooms

def bfs(grid, start):
    length = len(grid)
    q = deque([start])
    dist = {start: 0}
    while q:
        c = q.popleft()

        for move in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nr, nc = c[0] + move[0], c[1] + move[1]
            if nr < 0 or nc < 0 or nr > length - 1 or nc > length - 1:
                continue
            if grid[nr][nc] == "#":
                continue
            if (nr, nc) in dist:
                continue
            dist[(nr, nc)] = dist[c] + 1
            q.append((nr, nc))
    
    return dist

def find_costs(grid):
    entexmap = {}
    length = len(grid)
    enindex = length // 2

    di = {
        "l": (enindex, 0),
        "u": (0, enindex),
        "r": (enindex, length - 1),
        "d": (length - 1, enindex)
    }
    for d in ["l", "u", "r", "d"]:
        costs = bfs(grid, di[d])
        for dex in ["l", "u", "r", "d"]:
            if d == dex:
                continue

            if di[dex] in costs:
                entexmap[(d, dex)] = costs[di[dex]]

    return entexmap

def dijkstra(grid, costs, start):
    length = len(grid)
    dist = {start: 0}
    heap = [(0, start)]
    step = {
        "r": (0, 1, "l"),
        "l": (0, -1, "r"),
        "d": (1, 0, "u"),
        "u": (-1, 0, "d"),
    }

    while heap:
        d, (r, c, side) = heapq.heappop(heap)
        if d > dist[(r, c, side)]:
            continue

        sub = grid[r][c]
        for other in ["l", "u", "r", "d"]:
            if (side, other) in costs[sub]:
                nxt = (r, c, other)
                nd = d + costs[sub][(side, other)]
                if nd < dist.get(nxt, math.inf):
                    dist[nxt] = nd
                    heapq.heappush(heap, (nd, nxt))

        dr, dc, opp = step[side]
        nr, nc = r + dr, c + dc
        if 0 <= nr < length and 0 <= nc < length:
            nxt = (nr, nc, opp)
            nd = d + 1
            if nd < dist.get(nxt, math.inf):
                dist[nxt] = nd
                heapq.heappush(heap, (nd, nxt))

    return dist

def find_recursive_costs(grid, costs):
    entexmap = {}
    length = len(grid)
    enindex = length // 2

    di = {
        "l": (enindex, 0, "l"),
        "u": (0, enindex, "u"),
        "r": (enindex, length - 1, "r"),
        "d": (length - 1, enindex, "d"),
    }
    for d in ["l", "u", "r", "d"]:
        dist = dijkstra(grid, costs, di[d])
        for dex in ["l", "u", "r", "d"]:
            if d == dex:
                continue

            if di[dex] in dist:
                entexmap[(d, dex)] = dist[di[dex]]

    return entexmap

if __name__ == "__main__":
    rooms = parse("day12.input")
    
    costs = {}
    for name, (_, mundane) in rooms.items():
        costs[name] = find_costs(mundane)
    print(costs["T"])

    for _ in range(9):
        new_costs = {}
        for name, (recursive, _) in rooms.items():
            new_costs[name] = find_recursive_costs(recursive, costs)    
        costs = new_costs
        print(new_costs["T"])