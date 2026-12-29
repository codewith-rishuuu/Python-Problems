"""Classic greedy algorithms with clear input contracts."""
from typing import List, Tuple

def activity_selection(activities: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    """Choose a maximum-size set of non-overlapping (start, finish) activities."""
    for start, finish in activities:
        if finish < start:
            raise ValueError("finish must not precede start")
    chosen = []
    for activity in sorted(activities, key=lambda item: item[1]):
        if not chosen or activity[0] >= chosen[-1][1]:
            chosen.append(activity)
    return chosen

def minimum_coins(coins: List[int], amount: int) -> List[int]:
    """Greedy change-making; intended for canonical coin systems."""
    if amount < 0 or any(coin <= 0 for coin in coins):
        raise ValueError("amount must be non-negative and coins positive")
    result = []
    for coin in sorted(set(coins), reverse=True):
        while amount >= coin:
            amount -= coin
            result.append(coin)
    if amount:
        raise ValueError("amount cannot be formed using these coins")
    return result
