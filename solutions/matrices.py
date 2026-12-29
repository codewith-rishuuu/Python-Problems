"""Matrix helpers using nested Python lists."""

def transpose(matrix: list[list[int]]) -> list[list[int]]:
    """Return matrix transpose; empty matrices produce an empty list."""
    if not matrix:
        return []
    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError("matrix rows must have equal length")
    return [list(column) for column in zip(*matrix)]


def matrix_multiply(first: list[list[int]], second: list[list[int]]) -> list[list[int]]:
    """Multiply compatible matrices represented by rectangular lists."""
    if not first or not second:
        raise ValueError("matrices must not be empty")
    if any(len(row) != len(first[0]) for row in first):
        raise ValueError("first matrix must be rectangular")
    if any(len(row) != len(second[0]) for row in second):
        raise ValueError("second matrix must be rectangular")
    if len(first[0]) != len(second):
        raise ValueError("matrix dimensions are incompatible")
    columns = transpose(second)
    return [[sum(a * b for a, b in zip(row, column))
             for column in columns] for row in first]


def diagonal_sum(matrix: list[list[int]]) -> int:
    """Return the main diagonal sum of a square matrix."""
    if any(len(row) != len(matrix) for row in matrix):
        raise ValueError("matrix must be square")
    return sum(matrix[index][index] for index in range(len(matrix)))
