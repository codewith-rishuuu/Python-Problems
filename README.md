# Python Problem-Solving

A collection of beginner-friendly Python exercises and reusable solutions.

## Repository structure

- `Level 1.py` to `Level 5.py`: foundational practice exercises.
- `solutions/`: reusable, importable implementations.
- `tests/`: automated tests for reusable solutions.

## Number theory utilities

The `solutions.number_theory` module includes:

- Prime checks, prime lists, and prime factorization
- Armstrong, perfect, strong, automorphic, and Harshad number checks
- Digit sums and zero replacement
- Divisor listing, divisor counts, and proper-divisor sums

Example:

```python
from solutions.number_theory import is_prime, divisors

print(is_prime(29))   # True
print(divisors(12))   # [1, 2, 3, 4, 6, 12]
```

## Run the tests

Use Python 3.9 or newer. From the repository root, run:

```bash
python -m unittest discover -s tests -v
```

The tests use Python's built-in `unittest` framework; no third-party packages are required.
