"""Exercise 1: Even or Odd Number Classifier (Conditionals)."""

from __future__ import print_function
import sys


def classify_parity(number):
    """Return 'Even' or 'Odd' for any integer (including 0 and negatives)."""
    if number % 2 == 0:
        return "Even"
    return "Odd"


def main():
    if len(sys.argv) > 1:
        num = int(sys.argv[1])
    else:
        raw = raw_input("Enter an integer: ") if hasattr(__builtins__, "raw_input") or "raw_input" in dir(__builtins__) else input("Enter an integer: ")
        num = int(raw.strip())
    print("{0} is {1}".format(num, classify_parity(num)))


if __name__ == "__main__":
    main()
