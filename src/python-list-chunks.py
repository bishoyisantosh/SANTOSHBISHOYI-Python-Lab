def chunks(items, size):
    return [items[i:i + size] for i in range(0, len(items), size)]

print(chunks("A B C D E".split(), 2))
