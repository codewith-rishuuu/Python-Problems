"""Backtracking examples that build and explore candidate solutions."""

def subsets(values: list) -> list[list]:
    """Return the power set while preserving input order."""
    result = []

    def build(index, current):
        if index == len(values):
            result.append(current[:])
            return
        build(index + 1, current)
        current.append(values[index])
        build(index + 1, current)
        current.pop()

    build(0, [])
    return result


def permutations(values: list) -> list[list]:
    """Return permutations; duplicate input values may produce duplicates."""
    result, used, current = [], [False] * len(values), []

    def build():
        if len(current) == len(values):
            result.append(current[:])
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


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    """Find combinations summing to target; candidates must be positive."""
    if any(value <= 0 for value in candidates):
        raise ValueError("candidates must be positive")
    result = []

    def search(start, remaining, current):
        if remaining == 0:
            result.append(current[:])
            return
        for index in range(start, len(candidates)):
            value = candidates[index]
            if value > remaining:
                continue
            current.append(value)
            search(index, remaining - value, current)
            current.pop()

    search(0, target, [])
    return result
