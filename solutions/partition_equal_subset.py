"""Subset-sum dynamic programming for equal partition."""


def can_partition_equally(values: list) -> bool:
    """Return whether non-negative integers can be split into equal sums."""
    if any(value < 0 for value in values):
        raise ValueError("values must be non-negative")
    total = sum(values)
    if total % 2:
        return False
    target = total // 2
    possible = {0}
    for value in values:
        possible |= {subtotal + value for subtotal in possible if subtotal + value <= target}
        if target in possible:
            return True
    return target == 0
