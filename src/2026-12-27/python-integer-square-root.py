# Santosh Bishoyi | SANTOSHBISHOYI Python Lab
import sys
from math import isqrt
n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
r = isqrt(n)
print(f"Root: {r}")
print(f"{r*r} ≤ {n} < {(r+1)*(r+1)}")
