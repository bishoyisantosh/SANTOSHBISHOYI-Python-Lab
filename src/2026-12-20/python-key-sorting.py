import sys
devices = ['Monitor', 'Mouse', 'PC', 'Keyboard']
key = len if sys.argv[1] == 'Length' else lambda x: x
print(', '.join(sorted(devices, key=key)))
