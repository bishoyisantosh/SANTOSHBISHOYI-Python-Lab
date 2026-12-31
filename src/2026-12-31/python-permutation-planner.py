from itertools import permutations
items=("A","B","C")
for size in (1,2,3):
 plans=list(permutations(items,size)); print("length",size,"count",len(plans)); print(plans[:6])
