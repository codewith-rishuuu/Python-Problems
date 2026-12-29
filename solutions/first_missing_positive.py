"""Find the smallest missing positive integer in linear time."""


def first_missing_positive(values: list) -> int:
    """Return the smallest missing positive; mutate values in place."""
    n = len(values)
    for i in range(n):
        while 1 <= values[i] <= n and values[values[i] - 1] != values[i]:
            target = values[i] - 1
            values[i], values[target] = values[target], values[i]
    for i, value in enumerate(values):
        if value != i + 1:
            return i + 1
    return n + 1
