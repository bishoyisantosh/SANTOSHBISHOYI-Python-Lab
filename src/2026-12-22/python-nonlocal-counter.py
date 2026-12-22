import sys

def make_counter(start):
    count = start
    def increment():
        nonlocal count
        count += 1
        return count
    return increment
start = int(sys.argv[1]) if len(sys.argv) > 1 else 2
calls = int(sys.argv[2]) if len(sys.argv) > 2 else 3
counter = make_counter(start)
print(f"Call results: {[counter() for _ in range(calls)]}")
