"""Knuth-Morris-Pratt substring search."""

def prefix_function(pattern: str) -> list[int]:
    """Build longest proper-prefix/suffix lengths for every pattern position."""
    prefix = [0] * len(pattern)
    matched = 0
    for index in range(1, len(pattern)):
        while matched and pattern[index] != pattern[matched]:
            matched = prefix[matched - 1]
        if pattern[index] == pattern[matched]:
            matched += 1
        prefix[index] = matched
    return prefix


def find_substring(text: str, pattern: str) -> int:
    """Return first pattern index in text, or -1; empty pattern returns zero."""
    if pattern == "":
        return 0
    prefix = prefix_function(pattern)
    matched = 0
    for index, char in enumerate(text):
        while matched and char != pattern[matched]:
            matched = prefix[matched - 1]
        if char == pattern[matched]:
            matched += 1
            if matched == len(pattern):
                return index - len(pattern) + 1
    return -1
