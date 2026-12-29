"""Two-pointer algorithms for sorted arrays and strings."""

def pair_with_sum(sorted_values: list[int], target: int) -> tuple[int, int] | None:
    """Return a pair of values adding to target in a sorted list."""
    left, right = 0, len(sorted_values) - 1
    while left < right:
        total = sorted_values[left] + sorted_values[right]
        if total == target:
            return sorted_values[left], sorted_values[right]
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def remove_value(values: list[int], target: int) -> list[int]:
    """Return a new list without occurrences of target."""
    return [value for value in values if value != target]


def is_subsequence(candidate: str, text: str) -> bool:
    """Check whether candidate appears in text in the same order."""
    position = 0
    for char in text:
        if position < len(candidate) and candidate[position] == char:
            position += 1
    return position == len(candidate)


def container_max_area(heights: list[int]) -> int:
    """Maximum water container area for non-negative heights."""
    if any(height < 0 for height in heights):
        raise ValueError("heights must be non-negative")
    left, right, best = 0, len(heights) - 1, 0
    while left < right:
        best = max(best, (right - left) * min(heights[left], heights[right]))
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best
