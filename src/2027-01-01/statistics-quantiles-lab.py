from statistics import quantiles
scores = [42, 51, 58, 63, 67, 72, 81, 88, 94]
print("Scores:", scores)
print("Quartiles:", quantiles(scores, n=4))
print("Median:", quantiles(scores, n=2)[0])
