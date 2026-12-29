"""Interval merging and scheduling helpers."""

def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Merge overlapping inclusive intervals and return them sorted."""
    if not intervals:
        return []
    ordered = sorted(intervals)
    merged = []
    for start, end in ordered:
        if start > end:
            raise ValueError("interval start must not exceed end")
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)
    return [(start, end) for start, end in merged]


def can_attend_all_meetings(intervals: list[tuple[int, int]]) -> bool:
    """Return False if any meeting intervals overlap."""
    ordered = sorted(intervals)
    for start, end in ordered:
        if start > end:
            raise ValueError("interval start must not exceed end")
    return all(ordered[i][1] <= ordered[i + 1][0]
               for i in range(len(ordered) - 1))


def insert_interval(intervals: list[tuple[int, int]], new_interval: tuple[int, int]):
    """Insert an interval into sorted, non-overlapping intervals."""
    start, end = new_interval
    if start > end:
        raise ValueError("interval start must not exceed end")
    result, index = [], 0
    while index < len(intervals) and intervals[index][1] < start:
        result.append(intervals[index])
        index += 1
    while index < len(intervals) and intervals[index][0] <= end:
        start = min(start, intervals[index][0])
        end = max(end, intervals[index][1])
        index += 1
    result.append((start, end))
    return result + intervals[index:]
