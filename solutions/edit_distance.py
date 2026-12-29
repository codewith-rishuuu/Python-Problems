"""Edit distance and longest common subsequence dynamic programming."""

def levenshtein_distance(first: str, second: str) -> int:
    """Minimum insertions, deletions and substitutions to transform strings."""
    previous = list(range(len(second) + 1))
    for row, char_a in enumerate(first, start=1):
        current = [row]
        for column, char_b in enumerate(second, start=1):
            cost = 0 if char_a == char_b else 1
            current.append(min(
                current[-1] + 1,
                previous[column] + 1,
                previous[column - 1] + cost,
            ))
        previous = current
    return previous[-1]


def longest_common_subsequence(first: str, second: str) -> int:
    """Return LCS length using O(len(second)) auxiliary space."""
    previous = [0] * (len(second) + 1)
    for char_a in first:
        current = [0]
        for index, char_b in enumerate(second, start=1):
            if char_a == char_b:
                current.append(previous[index - 1] + 1)
            else:
                current.append(max(previous[index], current[-1]))
        previous = current
    return previous[-1]
