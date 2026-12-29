"""Dynamic programming solutions for coin change."""
def min_coins(coins, amount):
    if amount < 0 or any(coin <= 0 for coin in coins):
        raise ValueError("amount must be non-negative and coins positive")
    unreachable = amount + 1
    dp = [0] + [unreachable] * amount
    for subtotal in range(1, amount + 1):
        for coin in coins:
            if coin <= subtotal:
                dp[subtotal] = min(dp[subtotal], dp[subtotal - coin] + 1)
    return -1 if dp[amount] == unreachable else dp[amount]

def count_combinations(coins, amount):
    if amount < 0 or any(coin <= 0 for coin in coins):
        raise ValueError("amount must be non-negative and coins positive")
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:
        for subtotal in range(coin, amount + 1):
            dp[subtotal] += dp[subtotal - coin]
    return dp[amount]
