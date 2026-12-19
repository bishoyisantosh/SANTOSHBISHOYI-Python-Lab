import sys
def extension(name):
    name = name.strip()
    i = name.rfind('.')
    return name[i + 1:].lower() if 0 < i < len(name) - 1 else 'no extension'
print(extension(sys.argv[1]))
