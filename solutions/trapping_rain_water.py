"""Two-pointer solution for trapping rain water."""


def trapped_water(heights: list) -> int:
    """Return total trapped units for non-negative bar heights."""
    if any(height < 0 for height in heights):
        raise ValueError("heights must be non-negative")
    left, right = 0, len(heights) - 1
    left_max = right_max = water = 0
    while left < right:
        if heights[left] <= heights[right]:
            left_max = max(left_max, heights[left])
            water += left_max - heights[left]
            left += 1
        else:
            right_max = max(right_max, heights[right])
            water += right_max - heights[right]
            right -= 1
    return water
