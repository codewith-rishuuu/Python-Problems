"""Top-k frequent elements using a frequency map and bucket grouping."""

from collections import Counter


def top_k_frequent(values: list, k: int) -> list:
    """Return up to k most frequent values in O(n) expected time.

    Ties are deterministic: values with equal frequency follow first appearance.
    """
    if k <= 0 or not values:
        return []
    counts = Counter(values)
    first_seen = {}
    for index, value in enumerate(values):
        first_seen.setdefault(value, index)
    buckets = [[] for _ in range(len(values) + 1)]
    for value, count in counts.items():
        buckets[count].append(value)
    result = []
    for frequency in range(len(buckets) - 1, 0, -1):
        result.extend(sorted(buckets[frequency], key=first_seen.__getitem__))
        if len(result) >= k:
            return result[:k]
    return result
