# Santosh Bishoyi | SANTOSHBISHOYI Python Lab
import sys
from contextlib import suppress
raised = sys.argv[1] if len(sys.argv) > 1 else "KeyError"
allowed = sys.argv[2] if len(sys.argv) > 2 else "ValueError"
types = {"KeyError": KeyError, "ValueError": ValueError}
print("Before block")
try:
    with suppress(types[allowed]):
        if raised != "None":
            raise types[raised]("sample")
        print("Inside block completed")
    print("After block")
except (KeyError, ValueError) as exc:
    print("Caught outside: " + type(exc).__name__)
