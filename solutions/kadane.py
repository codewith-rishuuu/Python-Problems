"""Maximum subarray sum using Kadane's algorithm."""
def max_subarray_sum(values):
    if not values:
        raise ValueError("values must not be empty")
    current = best = values[0]
    for value in values[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best
