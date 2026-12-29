"""Insert and merge an interval into a sorted, non-overlapping interval list."""


def insert_interval(intervals: list, new_interval: list) -> list:
    """Return merged intervals without mutating either input."""
    if len(new_interval) != 2 or new_interval[0] > new_interval[1]:
        raise ValueError("new_interval must be [start, end] with start <= end")
    result = []
    start, end = new_interval
    index = 0
    while index < len(intervals) and intervals[index][1] < start:
        result.append(list(intervals[index]))
        index += 1
    while index < len(intervals) and intervals[index][0] <= end:
        start = min(start, intervals[index][0])
        end = max(end, intervals[index][1])
        index += 1
    result.append([start, end])
    result.extend([list(interval) for interval in intervals[index:]])
    return result
