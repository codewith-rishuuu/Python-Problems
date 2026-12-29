"""0/1 knapsack dynamic programming."""

def knapsack_01(weights: list[int], values: list[int], capacity: int) -> int:
    """Return maximum value under capacity; each item can be selected once."""
    if len(weights) != len(values):
        raise ValueError("weights and values must have equal length")
    if capacity < 0 or any(weight < 0 for weight in weights):
        raise ValueError("capacity and weights must be non-negative")
    best = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for current_capacity in range(capacity, weight - 1, -1):
            best[current_capacity] = max(
                best[current_capacity],
                best[current_capacity - weight] + value,
            )
    return best[capacity]
