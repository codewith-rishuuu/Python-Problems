"""Two Sum for a sorted array using two pointers."""


def two_sum_sorted(values: list, target) -> tuple:
    """Return 1-based indices of a matching pair, or an empty tuple."""
    left, right = 0, len(values) - 1
    while left < right:
        total = values[left] + values[right]
        if total == target:
            return left + 1, right + 1
        if total < target:
            left += 1
        else:
            right -= 1
    return ()
