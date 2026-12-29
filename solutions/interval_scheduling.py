"""Interval merging and room allocation utilities."""
from typing import List, Tuple

def merge_intervals(intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    if any(end < start for start, end in intervals):
        raise ValueError("interval end must not precede start")
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged

def minimum_meeting_rooms(intervals: List[Tuple[int, int]]) -> int:
    starts = sorted(start for start, _ in intervals)
    ends = sorted(end for _, end in intervals)
    if not intervals:
        return 0
    rooms = peak = end_index = 0
    for start in starts:
        if start < ends[end_index]:
            rooms += 1
            peak = max(peak, rooms)
        else:
            end_index += 1
    return peak
