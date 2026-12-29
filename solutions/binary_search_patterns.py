"""Binary-search patterns for sorted sequences."""
from typing import List, Optional

def lower_bound(values: List[int], target: int) -> int:
    """Return the first index whose value is >= target (len(values) if absent)."""
    lo, hi = 0, len(values)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if values[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo

def upper_bound(values: List[int], target: int) -> int:
    """Return the first index whose value is > target."""
    lo, hi = 0, len(values)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if values[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo

def search_range(values: List[int], target: int) -> List[int]:
    """Return first and last positions of target, or [-1, -1]."""
    left = lower_bound(values, target)
    right = upper_bound(values, target) - 1
    return [left, right] if left <= right and left < len(values) and values[left] == target else [-1, -1]
