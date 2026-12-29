"""Palindrome helpers for strings."""
from typing import Tuple

def is_palindrome(text: str) -> bool:
    return text == text[::-1]

def longest_palindromic_substring(text: str) -> str:
    if not text:
        return ""
    best = (0, 1)

    def expand(left, right):
        while left >= 0 and right < len(text) and text[left] == text[right]:
            left -= 1
            right += 1
        return left + 1, right

    for center in range(len(text)):
        for left, right in (expand(center, center), expand(center, center + 1)):
            if right - left > best[1] - best[0]:
                best = (left, right)
    return text[best[0]:best[1]]
