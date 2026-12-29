"""Searching algorithms for sorted and unsorted sequences."""

def linear_search(items: list[int], target: int) -> int:
    """Return first matching index, or -1."""
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1


def binary_search(items: list[int], target: int) -> int:
    """Find target in an ascending sorted list in O(log n) time."""
    left, right = 0, len(items) - 1
    while left <= right:
        middle = (left + right) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


def lower_bound(items: list[int], target: int) -> int:
    """Return the first index whose value is >= target (or len(items))."""
    left, right = 0, len(items)
    while left < right:
        middle = (left + right) // 2
        if items[middle] < target:
            left = middle + 1
        else:
            right = middle
    return left


def upper_bound(items: list[int], target: int) -> int:
    """Return the first index whose value is > target (or len(items))."""
    left, right = 0, len(items)
    while left < right:
        middle = (left + right) // 2
        if items[middle] <= target:
            left = middle + 1
        else:
            right = middle
    return left
