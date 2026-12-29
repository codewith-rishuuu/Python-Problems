"""Stack supporting constant-time minimum queries."""

class MinStack:
    def __init__(self):
        self._values = []
        self._minimums = []

    def push(self, value):
        self._values.append(value)
        if not self._minimums or value <= self._minimums[-1]:
            self._minimums.append(value)

    def pop(self):
        if not self._values:
            raise IndexError("pop from empty stack")
        value = self._values.pop()
        if value == self._minimums[-1]:
            self._minimums.pop()
        return value

    def top(self):
        if not self._values:
            raise IndexError("top of empty stack")
        return self._values[-1]

    def get_min(self):
        if not self._minimums:
            raise IndexError("minimum of empty stack")
        return self._minimums[-1]

    def __len__(self):
        return len(self._values)
