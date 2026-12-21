import sys

def describe(value, *, unit):
    return f"{value} {unit}"
value = int(sys.argv[1]) if len(sys.argv) > 1 else 12
unit = sys.argv[2] if len(sys.argv) > 2 else "MiB"
mode = sys.argv[3] if len(sys.argv) > 3 else "keyword"
try:
    result = describe(value, unit=unit) if mode == "keyword" else describe(value, unit)
    print(result)
except TypeError:
    print("TypeError: unit must be passed by keyword")
