from itertools import combinations
items = ["HTML", "Java", "Python", "SQL"]
pairs = list(combinations(items, 2))
for pair in pairs:
    print(" + ".join(pair))
print("Total pairs:", len(pairs))
