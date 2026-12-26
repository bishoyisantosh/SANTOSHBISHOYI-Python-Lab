# Santosh Bishoyi | SANTOSHBISHOYI Python Lab
import sys
from itertools import product
d = int(sys.argv[1]) if len(sys.argv) > 1 else 1
r = int(sys.argv[2]) if len(sys.argv) > 2 else 2
devices = ["PC", "Printer", "Scanner"][:d]
rooms = ["Lab A", "Lab B", "Lab C"][:r]
pairs = list(product(devices, rooms))
print(f"{len(pairs)} pairs")
for device, room in pairs:
    print(f"{device} / {room}")
