import sys

flags = [value == "yes" for value in (sys.argv[1:] or ["yes", "no", "yes"])]
print(f"all: {all(flags)} | any: {any(flags)}")
