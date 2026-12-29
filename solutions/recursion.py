"""Recursive solutions with explicit base cases."""

def factorial_recursive(number: int) -> int:
    """Calculate n! recursively for non-negative integers."""
    if number < 0:
        raise ValueError("number must be non-negative")
    if number < 2:
        return 1
    return number * factorial_recursive(number - 1)


def fibonacci(number: int) -> int:
    """Return the zero-indexed Fibonacci value using iteration."""
    if number < 0:
        raise ValueError("number must be non-negative")
    previous, current = 0, 1
    for _ in range(number):
        previous, current = current, previous + current
    return previous


def sum_nested(items: list) -> int:
    """Sum integers in a nested list structure."""
    total = 0
    for item in items:
        total += sum_nested(item) if isinstance(item, list) else item
    return total


def gcd_recursive(first: int, second: int) -> int:
    """Return the non-negative greatest common divisor."""
    first, second = abs(first), abs(second)
    if second == 0:
        return first
    return gcd_recursive(second, first % second)
