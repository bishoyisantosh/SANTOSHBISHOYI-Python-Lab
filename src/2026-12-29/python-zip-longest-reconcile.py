from itertools import zip_longest
expected = ["Mouse", "Keyboard", "Monitor", "Webcam"]
counted = ["Mouse", "Monitor", "Webcam"]
for left, right in zip_longest(expected, counted, fillvalue="—"):
    print(f"{left:10} | {right}")
