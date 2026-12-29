"""Quickselect for order statistics without fully sorting the input."""

import random


def kth_largest(values: list, k: int):
    """Return the k-th largest value (1-based), expected O(n) time.

    The input list is copied, so callers' data is not modified.
    """
    if not 1 <= k <= len(values):
        raise ValueError("k must be between 1 and the number of values")
    data = list(values)
    target = len(data) - k
    left, right = 0, len(data) - 1
    while left <= right:
        pivot = data[random.randint(left, right)]
        low, current, high = left, left, right
        while current <= high:
            if data[current] < pivot:
                data[low], data[current] = data[current], data[low]
                low += 1
                current += 1
            elif data[current] > pivot:
                data[current], data[high] = data[high], data[current]
                high -= 1
            else:
                current += 1
        if target < low:
            right = low - 1
        elif target > high:
            left = high + 1
        else:
            return data[target]
    raise RuntimeError("unreachable selection state")
