"""Sliding-window patterns for list and string problems."""

def max_sum_subarray(values: list[int], window_size: int) -> int:
    """Return maximum sum of a fixed-size contiguous window."""
    if window_size <= 0 or window_size > len(values):
        raise ValueError("window_size must be between 1 and len(values)")
    current = sum(values[:window_size])
    best = current
    for index in range(window_size, len(values)):
        current += values[index] - values[index - window_size]
        best = max(best, current)
    return best


def longest_unique_substring(text: str) -> int:
    """Return length of longest substring without repeated characters."""
    last_seen, left, best = {}, 0, 0
    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


def minimum_subarray_length(target: int, values: list[int]) -> int:
    """Smallest length with sum >= target for positive integer values; 0 if absent."""
    left, total, best = 0, 0, len(values) + 1
    for right, value in enumerate(values):
        if value <= 0:
            raise ValueError("all values must be positive")
        total += value
        while total >= target:
            best = min(best, right - left + 1)
            total -= values[left]
            left += 1
    return 0 if best == len(values) + 1 else best
