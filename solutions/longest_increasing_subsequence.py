"""Longest increasing subsequence in O(n log n)."""
from bisect import bisect_left

def length_of_lis(values):
    tails = []
    for value in values:
        position = bisect_left(tails, value)
        if position == len(tails):
            tails.append(value)
        else:
            tails[position] = value
    return len(tails)
