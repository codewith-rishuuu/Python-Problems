"""Sliding-window solution for longest substring without repeated characters."""


def longest_unique_length(text: str) -> int:
    """Return the maximum length of a substring with all distinct characters."""
    last_seen = {}
    left = best = 0
    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


def longest_unique_substring(text: str) -> str:
    """Return one longest substring with no repeated characters."""
    last_seen = {}
    left = best_start = best_length = 0
    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        if right - left + 1 > best_length:
            best_start, best_length = left, right - left + 1
    return text[best_start:best_start + best_length]
