from itertools import groupby
rows = [("Ticket 12", "Open"), ("Ticket 13", "Closed"), ("Ticket 14", "Open"), ("Ticket 15", "Pending"), ("Ticket 16", "Closed")]
for status, items in groupby(sorted(rows, key=lambda row: row[1]), key=lambda row: row[1]):
    print(status + ":", ", ".join(name for name, _ in items))
