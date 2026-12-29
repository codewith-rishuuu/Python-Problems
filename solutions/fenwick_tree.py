"""Fenwick tree (Binary Indexed Tree) for point updates and prefix sums."""
from typing import List

class FenwickTree:
    def __init__(self, size: int):
        if size < 0:
            raise ValueError("size must be non-negative")
        self.n = size
        self.tree = [0] * (size + 1)

    @classmethod
    def from_values(cls, values: List[int]):
        result = cls(len(values))
        for index, value in enumerate(values, 1):
            result.add(index, value)
        return result

    def add(self, index: int, delta: int) -> None:
        if not 1 <= index <= self.n:
            raise IndexError("index must be in [1, size]")
        while index <= self.n:
            self.tree[index] += delta
            index += index & -index

    def prefix_sum(self, index: int) -> int:
        if not 0 <= index <= self.n:
            raise IndexError("index must be in [0, size]")
        total = 0
        while index:
            total += self.tree[index]
            index -= index & -index
        return total

    def range_sum(self, left: int, right: int) -> int:
        if left < 1 or right > self.n or left > right:
            raise IndexError("expected 1 <= left <= right <= size")
        return self.prefix_sum(right) - self.prefix_sum(left - 1)
