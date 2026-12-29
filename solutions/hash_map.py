"""Hash-map patterns for frequency and grouping problems."""

def group_anagrams(words: list[str]) -> list[list[str]]:
    """Group words that are anagrams of one another."""
    groups = {}
    for word in words:
        key = tuple(sorted(word.casefold()))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


def most_common(values: list) -> tuple | None:
    """Return (value, count) for the most frequent item; None for empty input."""
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    if not counts:
        return None
    value = max(counts, key=counts.get)
    return value, counts[value]


def intersection(first: list, second: list) -> list:
    """Return unique common values in the order they first appear in first."""
    available = set(second)
    result = []
    for value in first:
        if value in available:
            result.append(value)
            available.remove(value)
    return result


def longest_consecutive(values: list[int]) -> int:
    """Return longest consecutive-value sequence length in O(n) average time."""
    numbers = set(values)
    best = 0
    for value in numbers:
        if value - 1 not in numbers:
            current = value
            while current in numbers:
                current += 1
            best = max(best, current - value)
    return best
