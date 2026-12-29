"""Minimum-cost path through a rectangular grid."""


def minimum_path_sum(grid: list) -> int:
    """Find minimum sum from top-left to bottom-right, moving right or down."""
    if not grid or not grid[0]:
        raise ValueError("grid must be non-empty")
    columns = len(grid[0])
    if any(len(row) != columns for row in grid):
        raise ValueError("grid must be rectangular")
    dp = [float("inf")] * columns
    dp[0] = 0
    for row in grid:
        for col, value in enumerate(row):
            if col == 0:
                dp[col] += value
            else:
                dp[col] = min(dp[col], dp[col - 1]) + value
    return dp[-1]
