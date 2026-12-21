import sys

from itertools import islice
def squares():
    number = 1
    while True:
        yield number * number
        number += 1
count = int(sys.argv[1]) if len(sys.argv) > 1 else 3
print(f"Yielded: {list(islice(squares(), count))}")
