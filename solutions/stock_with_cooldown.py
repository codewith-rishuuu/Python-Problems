"""Dynamic programming for stock trading with a one-day cooldown."""


def max_profit(prices: list) -> int:
    """Return maximum profit with unlimited trades and one-day cooldown.

    After selling, the next buy may occur only after one full day.
    """
    if not prices:
        return 0
    holding = -prices[0]
    sold = 0
    resting = 0
    for price in prices[1:]:
        previous_holding, previous_sold, previous_resting = holding, sold, resting
        holding = max(previous_holding, previous_resting - price)
        sold = previous_holding + price
        resting = max(previous_resting, previous_sold)
    return max(sold, resting)
