"""Longest increasing subsequence with reconstruction in O(n log n)."""

from bisect import bisect_left


def longest_increasing_subsequence(values: list) -> list:
    """Return one strictly increasing subsequence of maximum length."""
    if not values:
        return []
    tails = []
    tail_indices = []
    previous = [-1] * len(values)
    for index, value in enumerate(values):
        position = bisect_left(tails, value)
        if position == len(tails):
            tails.append(value)
            tail_indices.append(index)
        else:
            tails[position] = value
            tail_indices[position] = index
        if position > 0:
            previous[index] = tail_indices[position - 1]
    result = []
    cursor = tail_indices[-1]
    while cursor != -1:
        result.append(values[cursor])
        cursor = previous[cursor]
    return result[::-1]
