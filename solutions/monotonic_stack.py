"""Monotonic-stack patterns for next-greater and histogram problems."""

def next_greater_elements(values: list[int]) -> list[int]:
    """Return next greater value to the right, or -1 when absent."""
    result = [-1] * len(values)
    stack = []
    for index, value in enumerate(values):
        while stack and values[stack[-1]] < value:
            result[stack.pop()] = value
        stack.append(index)
    return result


def daily_temperatures(temperatures: list[int]) -> list[int]:
    """Days until a warmer temperature; zero when no warmer day exists."""
    result = [0] * len(temperatures)
    stack = []
    for day, temperature in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temperature:
            previous = stack.pop()
            result[previous] = day - previous
        stack.append(day)
    return result


def largest_rectangle_area(heights: list[int]) -> int:
    """Largest rectangle in a histogram in O(n) time."""
    if any(height < 0 for height in heights):
        raise ValueError("heights must be non-negative")
    stack, best = [], 0
    for index, height in enumerate(heights + [0]):
        while stack and heights[stack[-1]] > height:
            top = stack.pop()
            left = stack[-1] + 1 if stack else 0
            best = max(best, heights[top] * (index - left))
        stack.append(index)
    return best
