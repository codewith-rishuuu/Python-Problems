"""In-place quicksort using a three-way partition."""

def quick_sort(values: list[int]) -> list[int]:
    """Sort a list in place and return the same list."""
    def partition(low, high):
        pivot = values[(low + high) // 2]
        less, current, greater = low, low, high
        while current <= greater:
            if values[current] < pivot:
                values[less], values[current] = values[current], values[less]
                less += 1
                current += 1
            elif values[current] > pivot:
                values[current], values[greater] = values[greater], values[current]
                greater -= 1
            else:
                current += 1
        return less, greater

    def sort(low, high):
        if low >= high:
            return
        left, right = partition(low, high)
        sort(low, left - 1)
        sort(right + 1, high)

    sort(0, len(values) - 1)
    return values
