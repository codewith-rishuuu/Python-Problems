"""Common array/list algorithms with clear, beginner-friendly implementations."""

def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """Return indices of two distinct values adding to target, or None."""
    seen: dict[int, int] = {}
    for index, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return seen[complement], index
        seen[value] = index
    return None


def remove_duplicates_sorted(nums: list[int]) -> list[int]:
    """Return unique values from a sorted list, preserving order."""
    result = []
    for value in nums:
        if not result or result[-1] != value:
            result.append(value)
    return result


def rotate_right(nums: list[int], steps: int) -> list[int]:
    """Return a copy rotated right by steps; handles empty lists."""
    if not nums:
        return []
    steps %= len(nums)
    return nums[-steps:] + nums[:-steps] if steps else nums[:]


def maximum_subarray_sum(nums: list[int]) -> int:
    """Kadane's algorithm; raises ValueError for an empty input."""
    if not nums:
        raise ValueError("nums must not be empty")
    best = current = nums[0]
    for value in nums[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


def move_zeroes(nums: list[int]) -> list[int]:
    """Move zeroes to the end while keeping non-zero order stable."""
    return [value for value in nums if value != 0] + [0] * nums.count(0)


def merge_sorted(first: list[int], second: list[int]) -> list[int]:
    """Merge two already sorted lists in linear time."""
    merged, i, j = [], 0, 0
    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            merged.append(first[i]); i += 1
        else:
            merged.append(second[j]); j += 1
    return merged + first[i:] + second[j:]
