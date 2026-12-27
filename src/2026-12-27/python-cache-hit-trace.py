# Santosh Bishoyi | SANTOSHBISHOYI Python Lab
import sys
from functools import lru_cache
sequence = sys.argv[1] if len(sys.argv) > 1 else "2,3,4"
size = int(sys.argv[2]) if len(sys.argv) > 2 else 1
@lru_cache(maxsize=size)
def square(n):
    return n*n
out = [str(square(int(n))) for n in sequence.split(",")]
info = square.cache_info()
print("Results: " + ", ".join(out))
print(f"Hits: {info.hits}; misses: {info.misses}")
