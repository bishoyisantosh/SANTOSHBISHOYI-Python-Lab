from heapq import merge
streams = [[12, 25, 41], [8, 19, 32], [15, 28, 50]]
result = list(merge(*streams))
print("Merged:", result)
print("Smallest:", result[0], "Largest:", result[-1])
