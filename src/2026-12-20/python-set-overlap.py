import sys
sets = {'Lab A': {1, 2, 3}, 'Lab B': {2, 3, 4}, 'Lab C': {4, 5}}
common = sorted(sets[sys.argv[1]] & sets[sys.argv[2]])
print('Common: ' + (', '.join(map(str, common)) if common else 'None'))
