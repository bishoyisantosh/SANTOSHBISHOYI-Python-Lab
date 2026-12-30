from functools import lru_cache
@lru_cache(maxsize=3)
def route(code): return "Route "+code
for code in ["A","B","A","C","B","A"]: print(route(code))
print(route.cache_info())
