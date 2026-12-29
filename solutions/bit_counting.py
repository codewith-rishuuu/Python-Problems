"""Bit-counting and power-of-two helpers."""
def count_set_bits(number: int) -> int:
    """Count 1-bits in the absolute value using Brian Kernighan's method."""
    number = abs(number)
    count = 0
    while number:
        number &= number - 1
        count += 1
    return count

def is_power_of_two(number: int) -> bool:
    return number > 0 and (number & (number - 1)) == 0

def missing_number(values):
    """Find the missing value from a permutation of range(len(values)+1)."""
    missing = len(values)
    for index, value in enumerate(values):
        missing ^= index ^ value
    return missing
