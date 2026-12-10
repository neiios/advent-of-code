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
BASE_PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def step(cell, direction):
    return (cell[0] + direction[0], cell[1] + direction[1])


def known_trace(possible_shapes, cell):
    shapes = possible_shapes[cell]
    if len(shapes) != 1:
        return None
    shape = next(iter(shapes))
    if shape == "#":
        return None
    return shape


def shapes_align(cell, shape, neighbor, neighbor_shape):
    direction = (neighbor[0] - cell[0], neighbor[1] - cell[1])
    shape_connects = direction in CONNECTIONS[shape]
    neighbor_connects = OPPOSITE[direction] in CONNECTIONS[neighbor_shape]
    return shape_connects == neighbor_connects


def load_board(filename):
    with open(filename) as file:
        lines = file.read().splitlines()
    height = len(lines)
    width = len(lines[0])

    possible_shapes = {}
    total_traces = 0

    for row in range(-1, height + 1):
        for col in range(-1, width + 1):
            cell = (row, col)
            is_border = row < 0 or row >= height or col < 0 or col >= width
            if is_border:
                possible_shapes[cell] = {"#"}
            else:
                char = lines[row][col]
                if char == ".":
                    possible_shapes[cell] = set(TRACE_SHAPES)
                else:
                    possible_shapes[cell] = {char}
                if char != "#":
                    total_traces += 1

    return possible_shapes, total_traces


def closes_partial_loop(possible_shapes, start_cell, total_traces):
    start_shape = known_trace(possible_shapes, start_cell)
    if start_shape is None:
        return False

    first_direction = next(iter(CONNECTIONS[start_shape]))
    previous = start_cell
    current = step(start_cell, first_direction)
    loop_length = 1

    while current != start_cell:
        current_shape = known_trace(possible_shapes, current)
        if current_shape is None:
            return False

        back_direction = (previous[0] - current[0], previous[1] - current[1])
        if back_direction not in CONNECTIONS[current_shape]:
            return False

        for direction in CONNECTIONS[current_shape]:
            if direction != back_direction:
                previous = current
                current = step(current, direction)
                break
        loop_length += 1

    end_direction = (previous[0] - start_cell[0], previous[1] - start_cell[1])
    if end_direction not in CONNECTIONS[start_shape]:
        return False

    return loop_length < total_traces


def prune_invalid_shapes(possible_shapes, cell, neighbor, changes=None):
    old_shapes = possible_shapes[cell]
    valid_shapes = set()
    for shape in old_shapes:
        for neighbor_shape in possible_shapes[neighbor]:
            if shapes_align(cell, shape, neighbor, neighbor_shape):
                valid_shapes.add(shape)
                break

    if len(valid_shapes) == len(old_shapes):
        return False

    if changes is not None:
        changes.append((cell, old_shapes))
    possible_shapes[cell] = valid_shapes
    return True


def propagate(possible_shapes, start_cell=None, total_traces=None, changes=None):
    pending = deque()
    if start_cell is None:
        for cell in possible_shapes:
            for direction in DIRECTIONS:
                neighbor = step(cell, direction)
                if neighbor in possible_shapes:
                    pending.append((cell, neighbor))
    else:
        if closes_partial_loop(possible_shapes, start_cell, total_traces):
            return False
        for direction in DIRECTIONS:
            neighbor = step(start_cell, direction)
            if neighbor in possible_shapes:
                pending.append((neighbor, start_cell))

    while pending:
        cell, neighbor = pending.popleft()
        if not prune_invalid_shapes(possible_shapes, cell, neighbor, changes):
            continue
        if not possible_shapes[cell]:
            return False
        if total_traces is not None and closes_partial_loop(possible_shapes, cell, total_traces):
            return False
        for direction in DIRECTIONS:
            other = step(cell, direction)
            if other != neighbor and other in possible_shapes:
                pending.append((other, cell))
    return True


def is_valid_choice(possible_shapes, cell, shape, total_traces):
    changes = [(cell, possible_shapes[cell])]
    possible_shapes[cell] = {shape}
    valid = propagate(possible_shapes, cell, total_traces, changes)
    for changed_cell, old_shapes in reversed(changes):
        possible_shapes[changed_cell] = old_shapes
    return valid


def deduce_circuit(possible_shapes, total_traces):
    undecided = []
    for cell, shapes in possible_shapes.items():
        if len(shapes) > 1:
            undecided.append(cell)

    changed = True
    while changed:
        changed = False
        for cell in undecided:
            if len(possible_shapes[cell]) <= 1:
                continue
            for shape in list(possible_shapes[cell]):
                if len(possible_shapes[cell]) <= 1:
                    break
                if shape not in possible_shapes[cell]:
                    continue
                if not is_valid_choice(possible_shapes, cell, shape, total_traces):
                    possible_shapes[cell] = possible_shapes[cell] - {shape}
                    propagate(possible_shapes, cell, total_traces)
                    changed = True


def total_print_time(possible_shapes):
    total = 0
    for cell in possible_shapes:
        shape = known_trace(possible_shapes, cell)
        if shape is not None:
            row, col = cell
            total += BASE_PRINT_TIMES[shape] * (1 + row + col * 1000)
    return total


if __name__ == "__main__":
    possible_shapes, total_traces = load_board("day9.input")
    propagate(possible_shapes)
    part1 = total_print_time(possible_shapes)
    deduce_circuit(possible_shapes, total_traces)
    part2 = total_print_time(possible_shapes)
    print(part1)
    print(part2)
