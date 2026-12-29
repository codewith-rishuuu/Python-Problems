"""Binary search in a rotated sorted array with distinct values."""


def search_rotated(values: list, target) -> int:
    """Return target's index, or -1 when absent. Runs in O(log n)."""
    left, right = 0, len(values) - 1
    while left <= right:
        mid = (left + right) // 2
        if values[mid] == target:
            return mid
        if values[left] <= values[mid]:
            if values[left] <= target < values[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if values[mid] < target <= values[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1
