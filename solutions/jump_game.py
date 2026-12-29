"""Greedy reachability for the Jump Game problem."""


def can_reach_end(jumps: list) -> bool:
    """Return whether the last index is reachable from index zero."""
    if not jumps:
        return False
    if any(step < 0 for step in jumps):
        raise ValueError("jump lengths must be non-negative")
    farthest = 0
    for index, step in enumerate(jumps):
        if index > farthest:
            return False
        farthest = max(farthest, index + step)
        if farthest >= len(jumps) - 1:
            return True
    return True
