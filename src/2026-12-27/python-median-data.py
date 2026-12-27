# Santosh Bishoyi | SANTOSHBISHOYI Python Lab
import sys
from statistics import median
key = sys.argv[1] if len(sys.argv) > 1 else "odd"
data = {"odd": [9,3,7], "even": [40,10,30,20], "repeat": [4,4,8,12,16]}[key]
print("Ordered: " + ", ".join(map(str, sorted(data))))
print(f"Median: {median(data):g}")
