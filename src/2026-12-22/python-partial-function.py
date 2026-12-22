import sys

from functools import partial
def multiply(a, b):
    return a * b
factor = int(sys.argv[1]) if len(sys.argv) > 1 else 3
value = int(sys.argv[2]) if len(sys.argv) > 2 else 4
scale = partial(multiply, factor)
print(f"Bound multiplier: {factor} | Result: {scale(value)}")
