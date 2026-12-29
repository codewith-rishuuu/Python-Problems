"""Elementary sorting algorithms for learning and comparison."""

def bubble_sort(values: list[int]) -> list[int]:
    """Return a sorted copy using bubble sort (O(n squared))."""
    result = values[:]
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result


def insertion_sort(values: list[int]) -> list[int]:
    """Return a sorted copy using stable insertion sort."""
    result = values[:]
    for index in range(1, len(result)):
        current = result[index]
        position = index - 1
        while position >= 0 and result[position] > current:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = current
    return result


def selection_sort(values: list[int]) -> list[int]:
    """Return a sorted copy using selection sort."""
    result = values[:]
    for start in range(len(result)):
        smallest = min(range(start, len(result)), key=result.__getitem__)
        result[start], result[smallest] = result[smallest], result[start]
    return result
