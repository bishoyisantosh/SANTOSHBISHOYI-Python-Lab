import sys
count, ports = map(int, sys.argv[1:3])
devices = ['Mouse', 'Keyboard', 'Camera', 'Printer'][:count]
pairs = zip(devices, range(1, ports + 1))
print(' | '.join(f'{device} → Port {port}' for device, port in pairs))
