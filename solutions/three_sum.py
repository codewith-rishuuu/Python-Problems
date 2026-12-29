"""Unique triplets that sum to zero."""


def three_sum(values: list) -> list:
    """Return unique zero-sum triplets in O(n^2) time."""
    data = sorted(values)
    result = []
    for i in range(len(data) - 2):
        if i and data[i] == data[i - 1]:
            continue
        if data[i] > 0:
            break
        left, right = i + 1, len(data) - 1
        while left < right:
            total = data[i] + data[left] + data[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([data[i], data[left], data[right]])
                left += 1
                right -= 1
                while left < right and data[left] == data[left - 1]:
                    left += 1
                while left < right and data[right] == data[right + 1]:
                    right -= 1
    return result
