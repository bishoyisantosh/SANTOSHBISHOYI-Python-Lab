import sys

text = sys.argv[1] if len(sys.argv) > 1 else "room:lab:2"
sep = sys.argv[2] if len(sys.argv) > 2 else ":"
before, found, after = text.partition(sep)
print(f"Before: {before} | Separator: {found or '(empty)'} | After: {after or '(empty)'}")
