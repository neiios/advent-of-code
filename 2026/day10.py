from collections import deque
import heapq
import math
from pathlib import Path

CRYSTAL = "#"
ROBOT = "@"
SHELTER = "S"
DIRS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def load_regions(path):
    text = Path(path).read_text().strip()
    return [block.splitlines() for block in text.split("\n\n")]


def steps_to_shelter(region, start_pos):
    queue = deque([(start_pos, 0)])
    visited = {start_pos}

    while queue:
        (row, col), steps = queue.popleft()
        if region[row][col] == SHELTER:
            return steps

        for d_row, d_col in DIRS:
            next_pos = (row + d_row, col + d_col)
            if region[next_pos[0]][next_pos[1]] != CRYSTAL and next_pos not in visited:
                visited.add(next_pos)
                queue.append((next_pos, steps + 1))

    return math.inf


def solve1(regions):
    product = 1
    for region in regions:
        start_positions = [
            (row, col)
            for row in range(len(region))
            for col in range(len(region[0]))
            if region[row][col] == ROBOT
        ]
        product *= sum(steps_to_shelter(region, pos) for pos in start_positions)
    return product


def dists_to_shelter(region):
    dist = {}
    queue = deque()
    for row in range(len(region)):
        for col in range(len(region[0])):
            if region[row][col] == SHELTER:
                dist[(row, col)] = 0
                queue.append((row, col))

    while queue:
        row, col = queue.popleft()
        for d_row, d_col in DIRS:
            next_pos = (row + d_row, col + d_col)
            if region[next_pos[0]][next_pos[1]] != CRYSTAL and next_pos not in dist:
                dist[next_pos] = dist[(row, col)] + 1
                queue.append(next_pos)

    return dist


def move_all(region, positions, direction):
    d_row, d_col = direction
    return tuple(
        (row + d_row, col + d_col)
        if region[row + d_row][col + d_col] != CRYSTAL
        else (row, col)
        for row, col in positions
    )


def broadcast_steps(region, start_positions):
    dist_to_shelter = dists_to_shelter(region)

    def min_steps_left(positions):
        return max(dist_to_shelter[pos] for pos in positions)

    heap = [(min_steps_left(start_positions), 0, start_positions)]
    min_steps = {start_positions: 0}

    while heap:
        _, steps, positions = heapq.heappop(heap)
        if all(region[row][col] == SHELTER for row, col in positions):
            return steps
        if steps > min_steps.get(positions, math.inf):
            continue

        next_steps = steps + 1
        for direction in DIRS:
            next_positions = move_all(region, positions, direction)
            if next_positions == positions:
                continue
            if next_steps < min_steps.get(next_positions, math.inf):
                min_steps[next_positions] = next_steps
                est_total = next_steps + min_steps_left(next_positions)
                heapq.heappush(heap, (est_total, next_steps, next_positions))

    return math.inf


def solve2(regions):
    product = 1
    for region in regions:
        start_positions = tuple(
            (row, col)
            for row in range(len(region))
            for col in range(len(region[0]))
            if region[row][col] == ROBOT
        )
        product *= broadcast_steps(region, start_positions)
    return product


if __name__ == "__main__":
    example = load_regions("day10.example.input")
    puzzle = load_regions("day10.input")

    print(solve1(example))
    print(solve1(puzzle))
    print(solve2(example))
    print(solve2(puzzle))
