"""Exercise 4: Multiplication Table Generator (For Loop)."""

from __future__ import print_function
import sys


def build_multiplication_table(n, limit=10):
    """Return formatted lines for n * 1 through n * limit."""
    if limit < 1:
        raise ValueError("Limit must be at least 1.")
    lines = []
    for i in range(1, limit + 1):
        lines.append("{0} x {1} = {2}".format(n, i, n * i))
    return lines


def main():
    if len(sys.argv) >= 2:
        n = int(sys.argv[1])
        limit = int(sys.argv[2]) if len(sys.argv) >= 3 else 10
    else:
        reader = raw_input if sys.version_info[0] < 3 else input
        n = int(reader("Enter an integer for multiplication table: ").strip())
        limit = 10
    for row in build_multiplication_table(n, limit):
        print(row)


if __name__ == "__main__":
    main()
