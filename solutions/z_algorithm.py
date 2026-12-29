"""Z-algorithm for linear-time pattern matching."""


def z_array(sequence: str) -> list:
    """Return Z[i], the longest prefix match beginning at i; Z[0] is len."""
    n = len(sequence)
    z = [0] * n
    if n == 0:
        return z
    z[0] = n
    left = right = 0
    for i in range(1, n):
        if i <= right:
            z[i] = min(right - i + 1, z[i - left])
        while i + z[i] < n and sequence[z[i]] == sequence[i + z[i]]:
            z[i] += 1
        if i + z[i] - 1 > right:
            left, right = i, i + z[i] - 1
    return z


def find_occurrences(text: str, pattern: str) -> list:
    """Find all pattern start positions in text in O(n + m) time."""
    if not pattern:
        return list(range(len(text) + 1))
    separator = object()
    combined = list(pattern) + [separator] + list(text)
    z = z_array_generic(combined)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(combined)) if z[i] >= m]


def z_array_generic(sequence: list) -> list:
    """Generic-sequence variant used to keep the separator collision-free."""
    n = len(sequence)
    z = [0] * n
    if not n:
        return z
    z[0] = n
    left = right = 0
    for i in range(1, n):
        if i <= right:
            z[i] = min(right - i + 1, z[i - left])
        while i + z[i] < n and sequence[z[i]] == sequence[i + z[i]]:
            z[i] += 1
        if i + z[i] - 1 > right:
            left, right = i, i + z[i] - 1
    return z
