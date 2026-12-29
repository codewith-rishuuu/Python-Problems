"""Unit tests for solutions.number_theory."""

import unittest

from solutions.number_theory import (
    digit_sum,
    divisor_count,
    divisors,
    is_armstrong,
    is_automorphic,
    is_harshad,
    is_perfect,
    is_prime,
    is_strong,
    prime_factors,
    primes_up_to,
    proper_divisor_sum,
    replace_zeros,
)


class NumberTheoryTests(unittest.TestCase):
    def test_prime_checks(self):
        self.assertFalse(is_prime(-7))
        self.assertFalse(is_prime(1))
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(97))
        self.assertFalse(is_prime(100))

    def test_prime_lists_and_factorization(self):
        self.assertEqual(primes_up_to(12), [2, 3, 5, 7, 11])
        self.assertEqual(prime_factors(360), [2, 2, 2, 3, 3, 5])
        self.assertEqual(prime_factors(1), [])

    def test_special_number_checks(self):
        self.assertTrue(is_armstrong(153))
        self.assertFalse(is_armstrong(154))
        self.assertTrue(is_perfect(28))
        self.assertFalse(is_perfect(12))
        self.assertTrue(is_strong(145))
        self.assertTrue(is_automorphic(25))
        self.assertFalse(is_automorphic(26))
        self.assertTrue(is_harshad(18))
        self.assertFalse(is_harshad(19))

    def test_digit_operations(self):
        self.assertEqual(digit_sum(-1234), 10)
        self.assertEqual(replace_zeros(10020), 15525)
        self.assertEqual(replace_zeros(-100), -155)

    def test_divisors(self):
        self.assertEqual(divisors(1), [1])
        self.assertEqual(divisors(12), [1, 2, 3, 4, 6, 12])
        self.assertEqual(divisor_count(36), 9)
        self.assertEqual(proper_divisor_sum(28), 28)

    def test_invalid_divisor_input(self):
        with self.assertRaises(ValueError):
            divisors(0)


if __name__ == "__main__":
    unittest.main()
