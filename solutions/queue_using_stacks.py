"""Queue implementation backed by two stacks."""
class QueueUsingStacks:
    def __init__(self):
        self._incoming = []
        self._outgoing = []

    def enqueue(self, value):
        self._incoming.append(value)

    def _prepare(self):
        if not self._outgoing:
            while self._incoming:
                self._outgoing.append(self._incoming.pop())

    def dequeue(self):
        self._prepare()
        if not self._outgoing:
            raise IndexError("dequeue from empty queue")
        return self._outgoing.pop()

    def peek(self):
        self._prepare()
        if not self._outgoing:
            raise IndexError("peek from empty queue")
        return self._outgoing[-1]

    def __len__(self):
        return len(self._incoming) + len(self._outgoing)

    def is_empty(self):
        return len(self) == 0
