import sys
a, b, c = map(int, sys.argv[1:4])
first = {'lab': a}
second = {'lab': b, 'library': c}
merged = {**first, **second}
print(f"lab: {merged['lab']}, library: {merged['library']}; total: {sum(merged.values())}")
