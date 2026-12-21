import sys

values = {"empty list": [], "zero": 0, "empty string": "", "string zero": "0", "nonempty list": [0], "None": None}
key = sys.argv[1] if len(sys.argv) > 1 else "empty list"
print(f"bool(value): {bool(values[key])}")
