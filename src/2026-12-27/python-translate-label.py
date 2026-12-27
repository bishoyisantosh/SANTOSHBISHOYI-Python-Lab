# Santosh Bishoyi | SANTOSHBISHOYI Python Lab
import sys
sample = sys.argv[1] if len(sys.argv) > 1 else "X-Y_Z"
rule = sys.argv[2] if len(sys.argv) > 2 else "replace"
table = str.maketrans({"-": None, "_": None} if rule == "delete" else {"-": " ", "_": "/"})
print(sample.translate(table))
