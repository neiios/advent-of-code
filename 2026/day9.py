from collections import deque

UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)

DIRECTIONS = [UP, DOWN, LEFT, RIGHT]
OPPOSITE = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}

CONNECTIONS = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
    "#": set(),
}

TRACE_SHAPES = {"|", "-", "F", "7", "L", "J"}
BASE_PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0, ".": 0}


def tiles_can_touch(cell, tile, neighbor, neighbor_tile):
    direction = (neighbor[0] - cell[0], neighbor[1] - cell[1])
    opposite_direction = OPPOSITE[direction]
    tile_connects = direction in CONNECTIONS[tile]
    neighbor_connects = opposite_direction in CONNECTIONS[neighbor_tile]
    return tile_connects == neighbor_connects


def parse_grid(filename):
    lines = open(filename).read().splitlines()
    height = len(lines)
    width = len(lines[0])

    possible_tiles = {}
    adjacent_cells = {}

    for row in range(-1, height + 1):
        for col in range(-1, width + 1):
            cell = (row, col)
            is_border = row < 0 or row >= height or col < 0 or col >= width
            if is_border:
                possible_tiles[cell] = {"#"}
            else:
                symbol = lines[row][col]
                if symbol == ".":
                    possible_tiles[cell] = set(TRACE_SHAPES)
                else:
                    possible_tiles[cell] = {symbol}

            neighbors = []
            for row_offset, col_offset in DIRECTIONS:
                neighbor_row = row + row_offset
                neighbor_col = col + col_offset
                if -1 <= neighbor_row <= height and -1 <= neighbor_col <= width:
                    neighbors.append((neighbor_row, neighbor_col))
            adjacent_cells[cell] = neighbors

    return possible_tiles, adjacent_cells, height, width


def remove_unsupported_tiles(possible_tiles, cell, neighbor):
    impossible_tiles = set()
    for tile in possible_tiles[cell]:
        has_valid_partner = False
        for neighbor_tile in possible_tiles[neighbor]:
            if tiles_can_touch(cell, tile, neighbor, neighbor_tile):
                has_valid_partner = True
                break
        if not has_valid_partner:
            impossible_tiles.add(tile)

    if not impossible_tiles:
        return False

    possible_tiles[cell] -= impossible_tiles
    return True


def propagate_constraints(possible_tiles, adjacent_cells):
    checks_to_run = deque()
    for cell in possible_tiles:
        for neighbor in adjacent_cells[cell]:
            checks_to_run.append((cell, neighbor))

    while checks_to_run:
        cell, neighbor = checks_to_run.popleft()
        was_narrowed = remove_unsupported_tiles(possible_tiles, cell, neighbor)
        if was_narrowed:
            if not possible_tiles[cell]:
                return False
            for other_neighbor in adjacent_cells[cell]:
                if other_neighbor != neighbor:
                    checks_to_run.append((other_neighbor, cell))
    return True


def calculate_cost(possible_tiles, height, width):
    total = 0
    for row in range(height):
        for col in range(width):
            options = possible_tiles[(row, col)]
            if len(options) == 1:
                tile = next(iter(options))
                total += BASE_PRINT_TIMES[tile] * (1 + row + col * 1000)
    return total


def solve(filename):
    possible_tiles, adjacent_cells, height, width = parse_grid(filename)
    propagate_constraints(possible_tiles, adjacent_cells)
    return calculate_cost(possible_tiles, height, width)


if __name__ == "__main__":
    print(solve("day9.smallest.input"))
    print(solve("day9.example.input"))
    print(solve("day9.input"))
