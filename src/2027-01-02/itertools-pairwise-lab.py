from itertools import pairwise
values=[4,9,15,18,27]
for left,right in pairwise(values): print(f"{left} -> {right}; difference={right-left}")
