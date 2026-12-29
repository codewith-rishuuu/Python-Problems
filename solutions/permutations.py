"""Generate permutations of a sequence, including unique permutations."""


def permutations(values: list) -> list:
    """Return all positional permutations; duplicate values may repeat outputs."""
    result = []
    used = [False] * len(values)
    current = []
    def build():
        if len(current) == len(values):
            result.append(current.copy())
            return
        for index, value in enumerate(values):
            if used[index]:
                continue
            used[index] = True
            current.append(value)
            build()
            current.pop()
            used[index] = False
    build()
    return result


def unique_permutations(values: list) -> list:
    """Return distinct permutations even when input contains duplicates."""
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    result, current = [], []
    def build():
        if len(current) == len(values):
            result.append(current.copy())
            return
        for value in counts:
            if counts[value] == 0:
                continue
            counts[value] -= 1
            current.append(value)
            build()
            current.pop()
            counts[value] += 1
    build()
    return result
