"""Partition a string so each character occurs in at most one part."""


def partition_labels(text: str) -> list:
    """Return the lengths of the smallest greedy partitions."""
    last = {char: index for index, char in enumerate(text)}
    result = []
    start = end = 0
    for index, char in enumerate(text):
        end = max(end, last[char])
        if index == end:
            result.append(end - start + 1)
            start = index + 1
    return result
