# Santosh Bishoyi | SANTOSHBISHOYI Python Lab
import sys
import csv
record = sys.argv[1] if len(sys.argv) > 1 else "plain"
delimiter = sys.argv[2] if len(sys.argv) > 2 else ","
rows = {"plain": "A1,Lab East,3", "quoted": 'A1,"Lab, East",3', "semi": "A1;Lab East;3"}
for i, field in enumerate(next(csv.reader([rows[record]], delimiter=delimiter)), 1):
    print(f"{i}. {field}")
