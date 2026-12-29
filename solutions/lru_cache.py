"""Least-recently-used cache with O(1) average get and put operations."""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        if capacity < 0:
            raise ValueError("capacity must be non-negative")
        self.capacity = capacity
        self._items = OrderedDict()

    def get(self, key):
        """Return cached value or -1; mark a hit as most recently used."""
        if key not in self._items:
            return -1
        self._items.move_to_end(key)
        return self._items[key]

    def put(self, key, value) -> None:
        """Insert/update a key and evict the least recently used item if needed."""
        if self.capacity == 0:
            return
        if key in self._items:
            self._items.move_to_end(key)
        self._items[key] = value
        if len(self._items) > self.capacity:
            self._items.popitem(last=False)

    def __len__(self):
        return len(self._items)
