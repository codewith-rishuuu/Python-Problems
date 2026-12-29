"""General mathematical helpers for coding practice."""

def is_palindrome_number(number: int) -> bool:
    """Check integer palindrome without converting to a string."""
    if number < 0:
        return False
    original, reversed_number = number, 0
    while number:
        reversed_number = reversed_number * 10 + number % 10
        number //= 10
    return original == reversed_number


def lcm(first: int, second: int) -> int:
    """Return least common multiple; lcm(a, 0) is zero."""
    from math import gcd
    if first == 0 or second == 0:
        return 0
    return abs(first // gcd(first, second) * second)


def is_pythagorean_triplet(first: int, second: int, third: int) -> bool:
    """Check whether three positive integers form a Pythagorean triplet."""
    if min(first, second, third) <= 0:
        return False
    a, b, c = sorted((first, second, third))
    return a * a + b * b == c * c


def decimal_to_binary(number: int) -> str:
    """Convert a non-negative integer to its binary representation."""
    if number < 0:
        raise ValueError("number must be non-negative")
    return format(number, "b")


def binary_to_decimal(binary: str) -> int:
    """Convert a non-empty binary string to an integer."""
    if not binary or any(bit not in "01" for bit in binary):
        raise ValueError("binary must contain only 0 and 1")
    return int(binary, 2)
