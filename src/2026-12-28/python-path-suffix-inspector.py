from pathlib import Path

file = Path("annual.report.csv")
print("Name:", file.name)
print("Stem:", file.stem)
print("Suffix:", file.suffix)
