"""Unlimited-use combination sum via sorted backtracking."""


def combination_sum(candidates: list, target: int) -> list:
    """Return unique combinations summing to target; candidates must be positive."""
    if any(value <= 0 for value in candidates):
        raise ValueError("candidates must be positive")
    result, current = [], []
    ordered = sorted(set(candidates))
    def search(start, remaining):
        if remaining == 0:
            result.append(current.copy())
            return
        for index in range(start, len(ordered)):
            value = ordered[index]
            if value > remaining:
                break
            current.append(value)
            search(index, remaining - value)
            current.pop()
    search(0, target)
    return result
