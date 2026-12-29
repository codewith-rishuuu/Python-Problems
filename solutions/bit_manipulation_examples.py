"""Practical bitwise operations with explanatory function names."""

def get_bit(number: int, position: int) -> int:
    """Read a zero-indexed bit."""
    if number < 0 or position < 0:
        raise ValueError("number and position must be non-negative")
    return (number >> position) & 1


def set_bit(number: int, position: int) -> int:
    """Set a zero-indexed bit to one."""
    if number < 0 or position < 0:
        raise ValueError("number and position must be non-negative")
    return number | (1 << position)


def clear_bit(number: int, position: int) -> int:
    """Clear a zero-indexed bit."""
    if number < 0 or position < 0:
        raise ValueError("number and position must be non-negative")
    return number & ~(1 << position)


def xor_range(start: int, end: int) -> int:
    """XOR all integers in inclusive range [start, end]."""
    if start < 0 or end < start:
        raise ValueError("expected 0 <= start <= end")

    def xor_to(number):
        return (number, 1, number + 1, 0)[number % 4]

    return xor_to(end) ^ xor_to(start - 1) if start else xor_to(end)
