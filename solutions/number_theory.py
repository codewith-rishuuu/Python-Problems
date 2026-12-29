"""Reusable number-theory and digit utilities for beginner Python practice.

All public functions accept integers and either return a result or raise
ValueError when the mathematical input is outside the function's domain.
"""

from math import factorial, isqrt


def _digits(number: int) -> list[int]:
    """Return the decimal digits of an integer, ignoring its sign."""
    return [int(char) for char in str(abs(number))]


def is_prime(number: int) -> bool:
    """Return True when *number* is a prime integer."""
    if number < 2:
        return False
    if number % 2 == 0:
        return number == 2
    for divisor in range(3, isqrt(number) + 1, 2):
        if number % divisor == 0:
            return False
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return every prime number less than or equal to *limit*."""
    return [number for number in range(2, limit + 1) if is_prime(number)]


def prime_factors(number: int) -> list[int]:
    """Return prime factors with repetition; values below 2 return an empty list."""
    factors = []
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if number > 1:
        factors.append(number)
    return factors


def is_armstrong(number: int) -> bool:
    """Check whether a non-negative integer equals the sum of its digit powers."""
    if number < 0:
        return False
    digits = _digits(number)
    power = len(digits)
    return sum(digit ** power for digit in digits) == number


def proper_divisor_sum(number: int) -> int:
    """Return the sum of positive divisors smaller than *number*."""
    if number <= 1:
        return 0
    total = 1
    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            total += divisor
            paired = number // divisor
            if paired != divisor:
                total += paired
    return total


def is_perfect(number: int) -> bool:
    """Check whether a positive integer equals the sum of its proper divisors."""
    return number > 1 and proper_divisor_sum(number) == number


def is_strong(number: int) -> bool:
    """Check whether a non-negative integer equals the sum of digit factorials."""
    return number >= 0 and sum(factorial(digit) for digit in _digits(number)) == number


def is_automorphic(number: int) -> bool:
    """Check whether the square of a non-negative integer ends in that integer."""
    return number >= 0 and str(number * number).endswith(str(number))


def digit_sum(number: int) -> int:
    """Return the sum of the decimal digits of an integer."""
    return sum(_digits(number))


def is_harshad(number: int) -> bool:
    """Check whether a positive integer is divisible by its digit sum."""
    if number <= 0:
        return False
    return number % digit_sum(number) == 0


def divisors(number: int) -> list[int]:
    """Return all positive divisors of *number* in ascending order."""
    if number <= 0:
        raise ValueError("number must be a positive integer")
    lower, upper = [], []
    for divisor in range(1, isqrt(number) + 1):
        if number % divisor == 0:
            lower.append(divisor)
            paired = number // divisor
            if paired != divisor:
                upper.append(paired)
    return lower + upper[::-1]


def divisor_count(number: int) -> int:
    """Return the number of positive divisors of *number*."""
    return len(divisors(number))


def replace_zeros(number: int, replacement: int = 5) -> int:
    """Replace every zero digit while preserving a negative sign."""
    if replacement < 0 or replacement > 9:
        raise ValueError("replacement must be a single digit from 0 to 9")
    sign = -1 if number < 0 else 1
    replaced = str(abs(number)).replace("0", str(replacement))
    return sign * int(replaced)
