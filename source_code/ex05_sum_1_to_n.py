"""Exercise 5: Sum of Natural Numbers from 1 to N (Loop + Validation)."""

from __future__ import print_function
import sys


def sum_1_to_n(n):
    """Compute 1 + 2 + ... + n iteratively for n >= 0."""
    if n < 0:
        raise ValueError("N must be non-negative (got {0}).".format(n))
    total = 0
    current = 1
    while current <= n:
        total += current
        current += 1
    return total


def main():
    if len(sys.argv) >= 2:
        n = int(sys.argv[1])
    else:
        reader = raw_input if sys.version_info[0] < 3 else input
        n = int(reader("Enter non-negative integer N: ").strip())
    try:
        result = sum_1_to_n(n)
        print("Sum 1 to {0} = {1}".format(n, result))
    except ValueError as err:
        print("Validation Error:", err)
        sys.exit(1)


if __name__ == "__main__":
    main()
