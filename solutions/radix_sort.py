"""LSD radix sort for non-negative integers."""
from typing import List

def radix_sort(values: List[int]) -> List[int]:
    if any(value < 0 for value in values):
        raise ValueError("radix_sort accepts non-negative integers only")
    result = list(values)
    if not result:
        return result
    place = 1
    maximum = max(result)
    while maximum // place:
        counts = [0] * 10
        output = [0] * len(result)
        for value in result:
            counts[(value // place) % 10] += 1
        for i in range(1, 10):
            counts[i] += counts[i - 1]
        for value in reversed(result):
            digit = (value // place) % 10
            counts[digit] -= 1
            output[counts[digit]] = value
        result = output
        place *= 10
    return result
