from collections import Counter

labels = "mouse,keyboard,mouse,monitor,keyboard,mouse".split(",")
print(Counter(labels).most_common())
