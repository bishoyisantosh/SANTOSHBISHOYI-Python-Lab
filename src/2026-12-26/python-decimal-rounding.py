# Santosh Bishoyi | SANTOSHBISHOYI Python Lab
import sys
from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN
number = sys.argv[1] if len(sys.argv) > 1 else "2.345"
mode = sys.argv[2] if len(sys.argv) > 2 else "HALF_UP"
rounding = {"HALF_UP": ROUND_HALF_UP, "HALF_EVEN": ROUND_HALF_EVEN}[mode]
print(Decimal(number).quantize(Decimal("0.01"), rounding=rounding))
