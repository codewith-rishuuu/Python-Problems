"""Maximum subarray sum in a circular array."""


def max_subarray_sum_circular(values: list) -> int:
    """Return the maximum non-empty circular subarray sum in O(n) time."""
    if not values:
        raise ValueError("values must not be empty")
    total = values[0]
    max_ending = min_ending = max_best = min_best = values[0]
    for value in values[1:]:
        max_ending = max(value, max_ending + value)
        max_best = max(max_best, max_ending)
        min_ending = min(value, min_ending + value)
        min_best = min(min_best, min_ending)
        total += value
    if max_best < 0:
        return max_best
    return max(max_best, total - min_best)
