"""Maximum product of a contiguous subarray."""


def max_product_subarray(values: list) -> int:
    """Return the largest product among all non-empty contiguous subarrays."""
    if not values:
        raise ValueError("values must not be empty")
    maximum = minimum = best = values[0]
    for value in values[1:]:
        if value < 0:
            maximum, minimum = minimum, maximum
        maximum = max(value, maximum * value)
        minimum = min(value, minimum * value)
        best = max(best, maximum)
    return best
