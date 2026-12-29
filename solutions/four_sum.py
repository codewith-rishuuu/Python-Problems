"""Unique quadruplets that sum to a target."""


def four_sum(values: list, target) -> list:
    """Return unique quadruplets in O(n^3) time."""
    data = sorted(values)
    n = len(data)
    result = []
    for i in range(n - 3):
        if i and data[i] == data[i - 1]:
            continue
        for j in range(i + 1, n - 2):
            if j > i + 1 and data[j] == data[j - 1]:
                continue
            left, right = j + 1, n - 1
            while left < right:
                total = data[i] + data[j] + data[left] + data[right]
                if total < target:
                    left += 1
                elif total > target:
                    right -= 1
                else:
                    result.append([data[i], data[j], data[left], data[right]])
                    left += 1
                    right -= 1
                    while left < right and data[left] == data[left - 1]:
                        left += 1
                    while left < right and data[right] == data[right + 1]:
                        right -= 1
    return result
