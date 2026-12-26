# Santosh Bishoyi | SANTOSHBISHOYI Python Lab
import sys
from collections import defaultdict
av = sys.argv[1] if len(sys.argv) > 1 else "Speaker"
inp = sys.argv[2] if len(sys.argv) > 2 else "Scanner"
groups = defaultdict(list)
for category, item in [("AV", "Display"), ("Input", "Touchpad"), ("AV", av), ("Input", inp)]:
    groups[category].append(item)
for category, entries in groups.items():
    print(f"{category}: {', '.join(entries)}")
