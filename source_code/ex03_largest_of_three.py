"""Exercise 3: Largest of Three Numbers (Conditionals with Tie Handling)."""

from __future__ import print_function
import sys


def find_largest(a, b, c):
    """Return the largest of three numbers using explicit conditionals."""
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c


def main():
    if len(sys.argv) >= 4:
        a, b, c = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    else:
        reader = raw_input if sys.version_info[0] < 3 else input
        parts = reader("Enter three integers separated by spaces: ").strip().split()
        a, b, c = int(parts[0]), int(parts[1]), int(parts[2])
    print("Largest of ({0}, {1}, {2}) is {3}".format(a, b, c, find_largest(a, b, c)))


if __name__ == "__main__":
    main()
