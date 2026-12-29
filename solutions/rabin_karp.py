"""Rabin-Karp substring search using a rolling hash."""


def find_occurrences(text: str, pattern: str) -> list:
    """Return all starting indices where pattern occurs in text.

    Empty patterns match every boundary, from 0 through len(text).
    The hash is verified against the actual substring to handle collisions.
    """
    n, m = len(text), len(pattern)
    if m == 0:
        return list(range(n + 1))
    if m > n:
        return []

    base, modulus = 256, 1_000_000_007
    high = pow(base, m - 1, modulus)
    target_hash = window_hash = 0
    for i in range(m):
        target_hash = (target_hash * base + ord(pattern[i])) % modulus
        window_hash = (window_hash * base + ord(text[i])) % modulus

    matches = []
    for start in range(n - m + 1):
        if target_hash == window_hash and text[start:start + m] == pattern:
            matches.append(start)
        if start < n - m:
            window_hash = (window_hash - ord(text[start]) * high) % modulus
            window_hash = (window_hash * base + ord(text[start + m])) % modulus
    return matches
