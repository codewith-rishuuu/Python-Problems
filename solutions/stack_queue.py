"""Simple stack and queue implementations using Python lists."""

class Stack:
    """Last-in, first-out collection."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self):
        return len(self._items)


class Queue:
    """First-in, first-out collection."""

    def __init__(self):
        self._items = []
        self._front = 0

    def enqueue(self, value):
        self._items.append(value)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        value = self._items[self._front]
        self._front += 1
        if self._front > 32 and self._front * 2 >= len(self._items):
            self._items = self._items[self._front:]
            self._front = 0
        return value

    def is_empty(self) -> bool:
        return self._front == len(self._items)

    def __len__(self):
        return len(self._items) - self._front
