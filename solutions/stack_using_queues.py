"""Stack implementation backed by a single queue."""
from collections import deque

class StackUsingQueue:
    def __init__(self):
        self._queue = deque()

    def push(self, value):
        self._queue.append(value)
        for _ in range(len(self._queue) - 1):
            self._queue.append(self._queue.popleft())

    def pop(self):
        if not self._queue:
            raise IndexError("pop from empty stack")
        return self._queue.popleft()

    def top(self):
        if not self._queue:
            raise IndexError("top from empty stack")
        return self._queue[0]

    def __len__(self):
        return len(self._queue)
