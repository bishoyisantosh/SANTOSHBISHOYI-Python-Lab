import sys, itertools
def encode(text):
    if not (1 <= len(text) <= 40 and all('a' <= c <= 'z' for c in text)):
        return 'Enter 1–40 lowercase letters.'
    return ''.join(ch + str(len(list(group))) for ch, group in itertools.groupby(text))
print(encode(sys.argv[1]))
