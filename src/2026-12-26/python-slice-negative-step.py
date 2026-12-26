# Santosh Bishoyi | SANTOSHBISHOYI Python Lab
import sys
start = int(sys.argv[1]) if len(sys.argv) > 1 else 3
step = int(sys.argv[2]) if len(sys.argv) > 2 else -1
letters = ["A", "B", "C", "D", "E"]
print(" ".join(letters[start::step]))
