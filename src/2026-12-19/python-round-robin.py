import sys
items = sys.argv[1].split()
n = int(sys.argv[2])
groups = [[] for _ in range(n)]
for i, item in enumerate(items):
    groups[i % n].append(item)
print(' | '.join(str(i + 1) + ': ' + ', '.join(g) for i, g in enumerate(groups)))
