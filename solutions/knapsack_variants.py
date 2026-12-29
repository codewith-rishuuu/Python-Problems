"""Knapsack variants: unbounded and subset-sum reachability."""
from typing import List

def unbounded_knapsack(weights: List[int], values: List[int], capacity: int) -> int:
    if len(weights) != len(values) or capacity < 0 or any(w <= 0 for w in weights):
        raise ValueError("invalid weights, values, or capacity")
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for current in range(weight, capacity + 1):
            dp[current] = max(dp[current], dp[current - weight] + value)
    return dp[capacity]

def can_partition_equal(values: List[int]) -> bool:
    if any(value < 0 for value in values):
        raise ValueError("values must be non-negative")
    total = sum(values)
    if total % 2:
        return False
    target = total // 2
    possible = {0}
    for value in values:
        possible |= {subtotal + value for subtotal in possible if subtotal + value <= target}
    return target in possible
