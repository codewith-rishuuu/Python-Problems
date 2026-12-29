"""Count paths through a rectangular grid moving only right or down."""
def unique_paths(rows, columns):
    if rows <= 0 or columns <= 0:
        return 0
    dp = [1] * columns
    for _ in range(1, rows):
        for col in range(1, columns):
            dp[col] += dp[col - 1]
    return dp[-1]

def unique_paths_with_obstacles(grid):
    if not grid or not grid[0]:
        return 0
    columns = len(grid[0])
    if any(len(row) != columns for row in grid):
        raise ValueError("grid must be rectangular")
    dp = [0] * columns
    dp[0] = 1 if grid[0][0] == 0 else 0
    for row in grid:
        for col in range(columns):
            if row[col]:
                dp[col] = 0
            elif col:
                dp[col] += dp[col - 1]
    return dp[-1]
