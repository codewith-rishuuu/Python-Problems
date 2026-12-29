"""Minimum window substring with a frequency counter."""

from collections import Counter


def min_window(source: str, target: str) -> str:
    """Return the shortest source substring containing target's characters.

    Character multiplicities matter. Return an empty string if no window exists.
    """
    if not target or len(target) > len(source):
        return ""
    need = Counter(target)
    missing = len(target)
    left = 0
    best_start, best_length = 0, len(source) + 1

    for right, char in enumerate(source):
        if need[char] > 0:
            missing -= 1
        need[char] -= 1
        while missing == 0:
            length = right - left + 1
            if length < best_length:
                best_start, best_length = left, length
            outgoing = source[left]
            need[outgoing] += 1
            if need[outgoing] > 0:
                missing += 1
            left += 1
    return "" if best_length > len(source) else source[best_start:best_start + best_length]
