"""Memory-optimized Levenshtein edit distance."""


def edit_distance(first: str, second: str) -> int:
    """Return minimum insertions, deletions, and substitutions in O(mn) time."""
    if len(first) < len(second):
        first, second = second, first
    previous = list(range(len(second) + 1))
    for row, char_a in enumerate(first, 1):
        current = [row]
        for col, char_b in enumerate(second, 1):
            current.append(min(
                current[-1] + 1,
                previous[col] + 1,
                previous[col - 1] + (char_a != char_b),
            ))
        previous = current
    return previous[-1]
