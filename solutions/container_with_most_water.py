"""Maximum water container using a two-pointer scan."""


def max_container_area(heights: list) -> int:
    """Return maximum area between two vertical lines."""
    if any(height < 0 for height in heights):
        raise ValueError("heights must be non-negative")
    left, right, best = 0, len(heights) - 1, 0
    while left < right:
        best = max(best, min(heights[left], heights[right]) * (right - left))
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best
