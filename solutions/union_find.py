"""Disjoint-set union (Union-Find) with path compression and union by size."""

class DisjointSet:
    def __init__(self, size: int):
        if size < 0:
            raise ValueError("size must be non-negative")
        self.parent = list(range(size))
        self.size = [1] * size
        self.components = size

    def find(self, item: int) -> int:
        if item < 0 or item >= len(self.parent):
            raise IndexError("item is outside the disjoint set")
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, first: int, second: int) -> bool:
        """Join two sets; return True only when two components were merged."""
        root_a, root_b = self.find(first), self.find(second)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        self.components -= 1
        return True

    def connected(self, first: int, second: int) -> bool:
        return self.find(first) == self.find(second)
