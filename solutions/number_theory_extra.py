"""Additional number-theory algorithms for practice."""

def sieve_of_eratosthenes(limit: int) -> list[int]:
    """Return all primes <= limit using the sieve of Eratosthenes."""
    if limit < 2:
        return []
    prime = [True] * (limit + 1)
    prime[0] = prime[1] = False
    for number in range(2, int(limit ** 0.5) + 1):
        if prime[number]:
            for multiple in range(number * number, limit + 1, number):
                prime[multiple] = False
    return [number for number, is_prime in enumerate(prime) if is_prime]


def extended_gcd(first: int, second: int) -> tuple[int, int, int]:
    """Return (g, x, y) such that first*x + second*y == g == gcd."""
    if second == 0:
        return abs(first), 1 if first >= 0 else -1, 0
    gcd, x1, y1 = extended_gcd(second, first % second)
    return gcd, y1, x1 - (first // second) * y1


def modular_power(base: int, exponent: int, modulus: int) -> int:
    """Compute base**exponent modulo modulus using exponentiation by squaring."""
    if exponent < 0 or modulus <= 0:
        raise ValueError("exponent must be non-negative and modulus positive")
    result = 1
    base %= modulus
    while exponent:
        if exponent & 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent >>= 1
    return result
