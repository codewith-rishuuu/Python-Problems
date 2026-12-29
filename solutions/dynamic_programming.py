"""Classic dynamic-programming examples."""

def climbing_stairs(steps: int) -> int:
    """Count ways to climb n steps taking one or two steps at a time."""
    if steps < 0:
        raise ValueError("steps must be non-negative")
    previous, current = 1, 1
    for _ in range(steps):
        previous, current = current, previous + current
    return previous


def coin_change(coins: list[int], amount: int) -> int:
    """Minimum coins needed to make amount; return -1 when impossible."""
    if amount < 0 or any(coin <= 0 for coin in coins):
        raise ValueError("amount must be non-negative and coins positive")
    best = [amount + 1] * (amount + 1)
    best[0] = 0
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                best[value] = min(best[value], best[value - coin] + 1)
    return best[amount] if best[amount] <= amount else -1


def longest_increasing_subsequence(values: list[int]) -> int:
    """Return LIS length in O(n log n) time."""
    from bisect import bisect_left
    tails = []
    for value in values:
        index = bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)


def minimum_path_sum(grid: list[list[int]]) -> int:
    """Minimum top-left to bottom-right path sum, moving right or down."""
    if not grid or not grid[0]:
        raise ValueError("grid must not be empty")
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("grid must be rectangular")
    costs = [float("inf")] * width
    costs[0] = 0
    for row in grid:
        costs[0] += row[0]
        for column in range(1, width):
            costs[column] = min(costs[column], costs[column - 1]) + row[column]
    return int(costs[-1])
