def find_squares(grid, r, c):
    acc = 0
    for c2 in range(c + 1, len(grid[0])):
        d = c2 - c
        if r+d > len(grid) - 1:
            break

        if grid[r][c] == grid[r][c2] == grid[r + d][c] == grid[r + d][c2] == '#':
            acc += 1
    return acc


def find_squares2(grid, r, c):
    acc = 0
    for c2 in range(c + 1, len(grid[0])):
        d = c2 - c
        if r+d > len(grid) - 1:
            break

        for slide in range(d):
            if '#' == grid[r][c + slide] == grid[r + slide][c2] == grid[r + d - slide][c] == grid[r + d][c2 - slide]:
                acc += 1
    return acc


def solve(grid):
    acc = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            acc += find_squares(grid, r, c)
    return acc

def solve2(grid):
    acc = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            acc += find_squares2(grid, r, c)
    return acc

if __name__ == "__main__":
    f = open("day3.input").read()
    grid = f.splitlines()

    print(solve(grid))
    print(solve2(grid))

