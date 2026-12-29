"""Count sign assignments that produce a target sum."""


def count_target_sum_ways(values: list, target: int) -> int:
    """Return the number of +/- assignments whose sum equals target."""
    if any(value < 0 for value in values):
        raise ValueError("values must be non-negative")
    total = sum(values)
    if abs(target) > total or (total + target) % 2:
        return 0
    subset_sum = (total + target) // 2
    ways = [0] * (subset_sum + 1)
    ways[0] = 1
    for value in values:
        for current in range(subset_sum, value - 1, -1):
            ways[current] += ways[current - value]
    return ways[subset_sum]
