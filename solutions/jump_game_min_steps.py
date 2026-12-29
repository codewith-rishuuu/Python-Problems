"""Minimum jumps to reach the final index."""


def minimum_jumps(jumps: list) -> int:
    """Return the fewest jumps needed, or -1 when the end is unreachable."""
    if not jumps:
        return -1
    if any(step < 0 for step in jumps):
        raise ValueError("jump lengths must be non-negative")
    if len(jumps) == 1:
        return 0
    steps = current_end = farthest = 0
    for index in range(len(jumps) - 1):
        farthest = max(farthest, index + jumps[index])
        if index == current_end:
            if farthest == current_end:
                return -1
            steps += 1
            current_end = farthest
            if current_end >= len(jumps) - 1:
                return steps
    return -1
