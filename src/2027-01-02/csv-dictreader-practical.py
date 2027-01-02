import csv, io
sample = "item,qty\nPen,12\nBook,5\nFile,8\n"
rows = list(csv.DictReader(io.StringIO(sample)))
print("Rows:", rows)
print("Quantity total:", sum(int(row["qty"]) for row in rows))
