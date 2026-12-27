"""Exercise 2: Positive, Negative, or Zero Analyzer (Conditionals)."""

from __future__ import print_function
import sys


def classify_sign(number):
    """Classify a numeric value as Positive, Negative, or Zero."""
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    return "Zero"


def main():
    if len(sys.argv) > 1:
        num = float(sys.argv[1])
    else:
        reader = raw_input if sys.version_info[0] < 3 else input
        num = float(reader("Enter a number: ").strip())
    display = int(num) if num.is_integer() else num
    print("{0} is {1}".format(display, classify_sign(num)))


if __name__ == "__main__":
    main()
