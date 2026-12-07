def rref(matrix, num_vars=None, eps=1e-9):
    if not matrix:
        return []

    rows = [[0.0 if -eps < x < eps else float(x) for x in row] for row in matrix]
    num_rows = len(rows)
    if num_vars is None:
        num_vars = len(rows[0]) - 1
    pivot_row = 0

    for col in range(num_vars):
        pivot = next((r for r in range(pivot_row, num_rows) if rows[r][col]), None)
        if pivot is None:
            continue

        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        prow = rows[pivot_row]
        inv = 1.0 / prow[col]
        nz = []
        for j, v in enumerate(prow):
            if v:
                nv = v * inv
                if -eps < nv < eps:
                    prow[j] = 0.0
                else:
                    prow[j] = nv
                    nz.append((j, nv))

        for r in range(num_rows):
            if r != pivot_row and rows[r][col]:
                factor = rows[r][col]
                target = rows[r]
                for j, v in nz:
                    nv = target[j] - factor * v
                    target[j] = 0.0 if -eps < nv < eps else nv

        pivot_row += 1
        if pivot_row == num_rows:
            break

    return rows
