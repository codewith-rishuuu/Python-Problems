"""Backtracking solver for the N-Queens puzzle."""


def solve_n_queens(n: int) -> list:
    """Return all boards as lists of strings; each solution uses one queen per row."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return [[]]
    columns, descending, ascending = set(), set(), set()
    placement, solutions = [], []
    def place(row):
        if row == n:
            solutions.append(["." * col + "Q" + "." * (n - col - 1) for col in placement])
            return
        for col in range(n):
            down, up = row - col, row + col
            if col in columns or down in descending or up in ascending:
                continue
            columns.add(col); descending.add(down); ascending.add(up)
            placement.append(col)
            place(row + 1)
            placement.pop()
            columns.remove(col); descending.remove(down); ascending.remove(up)
    place(0)
    return solutions
