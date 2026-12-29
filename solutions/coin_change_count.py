"""Count combinations for an unlimited supply of each coin."""


def count_combinations(coins: list, amount: int) -> int:
    """Return number of unordered combinations; coin values must be positive."""
    if amount < 0:
        return 0
    if any(coin <= 0 for coin in coins):
        raise ValueError("coin values must be positive")
    ways = [0] * (amount + 1)
    ways[0] = 1
    for coin in sorted(set(coins)):
        for total in range(coin, amount + 1):
            ways[total] += ways[total - coin]
    return ways[amount]
