from itertools import product
devices=["Laptop","Tablet"]
oses=["Linux","Windows"]
for pair in product(devices,oses): print(pair)
