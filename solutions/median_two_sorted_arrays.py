"""Median of two sorted arrays in logarithmic time."""


def find_median_sorted_arrays(first: list, second: list) -> float:
    """Return the combined median in O(log(min(m, n))) time."""
    if len(first) > len(second):
        first, second = second, first
    m, n = len(first), len(second)
    if m + n == 0:
        raise ValueError("at least one array must be non-empty")
    left, right = 0, m
    half = (m + n + 1) // 2
    while left <= right:
        cut_first = (left + right) // 2
        cut_second = half - cut_first
        first_left = first[cut_first - 1] if cut_first else float("-inf")
        first_right = first[cut_first] if cut_first < m else float("inf")
        second_left = second[cut_second - 1] if cut_second else float("-inf")
        second_right = second[cut_second] if cut_second < n else float("inf")
        if first_left <= second_right and second_left <= first_right:
            if (m + n) % 2:
                return float(max(first_left, second_left))
            return (max(first_left, second_left) + min(first_right, second_right)) / 2.0
        if first_left > second_right:
            right = cut_first - 1
        else:
            left = cut_first + 1
    raise ValueError("inputs must be sorted in non-decreasing order")
