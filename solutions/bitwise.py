"""Bit manipulation utilities for non-negative integers."""

def is_power_of_two(number: int) -> bool:
    """Return True when number is a positive power of two."""
    return number > 0 and (number & (number - 1)) == 0


def count_set_bits(number: int) -> int:
    """Count one-bits in a non-negative integer."""
    if number < 0:
        raise ValueError("number must be non-negative")
    count = 0
    while number:
        number &= number - 1
        count += 1
    return count


def single_number(values: list[int]) -> int:
    """Find the value occurring once when all others occur exactly twice."""
    result = 0
    for value in values:
        result ^= value
    return result


def is_even(number: int) -> bool:
    """Check parity using the least significant bit."""
    return (number & 1) == 0
