"""Combinatorics helpers using Python's exact integer arithmetic."""
from math import factorial
from typing import List

def combinations_count(n: int, r: int) -> int:
    if n < 0 or r < 0 or r > n:
        return 0
    r = min(r, n - r)
    result = 1
    for i in range(1, r + 1):
        result = result * (n - r + i) // i
    return result

def permutations_count(n: int, r: int) -> int:
    if n < 0 or r < 0 or r > n:
        return 0
    result = 1
    for value in range(n - r + 1, n + 1):
        result *= value
    return result

def pascal_triangle(rows: int) -> List[List[int]]:
    if rows < 0:
        raise ValueError("rows must be non-negative")
    triangle = []
    for row in range(rows):
        current = [1] * (row + 1)
        for col in range(1, row):
            current[col] = triangle[row - 1][col - 1] + triangle[row - 1][col]
        triangle.append(current)
    return triangle
