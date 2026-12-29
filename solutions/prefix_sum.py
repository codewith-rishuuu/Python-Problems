"""Prefix-sum techniques for range queries."""

def build_prefix_sum(values: list[int]) -> list[int]:
    """Return prefix sums with a leading zero for convenient ranges."""
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)
    return prefix


def range_sum(prefix: list[int], start: int, end: int) -> int:
    """Return sum of values in inclusive [start, end] using prefix sums."""
    if len(prefix) < 1 or start < 0 or end < start or end >= len(prefix) - 1:
        raise IndexError("invalid inclusive range")
    return prefix[end + 1] - prefix[start]


def has_subarray_sum(values: list[int], target: int) -> bool:
    """Check for a contiguous subarray with sum target, including negatives."""
    seen = {0}
    running = 0
    for value in values:
        running += value
        if running - target in seen:
            return True
        seen.add(running)
    return False
