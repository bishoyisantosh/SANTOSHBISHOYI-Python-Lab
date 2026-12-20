import sys
start = int(sys.argv[1])
devices = ['Mouse', 'Keyboard', 'Monitor'] if sys.argv[2] == 'Lab' else ['Printer', 'Scanner', 'Router']
print(' | '.join(f'{i}: {device}' for i, device in enumerate(devices, start)))

