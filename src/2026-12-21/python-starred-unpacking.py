import sys

items = (sys.argv[1] if len(sys.argv) > 1 else "PC,RAM,SSD").split(",")
first, *middle, last = items
print(f"First: {first} | Middle: [{', '.join(middle)}] | Last: {last}")
