import sys

from dataclasses import dataclass
@dataclass
class Device:
    name: str
    port: int
a = int(sys.argv[1]) if len(sys.argv) > 1 else 2
b = int(sys.argv[2]) if len(sys.argv) > 2 else 3
name = sys.argv[3] if len(sys.argv) > 3 else "PC"
print(f"Equal records: {Device('PC', a) == Device(name, b)}")
