def reorder(stock, target, threshold):
    if stock < threshold:
        return max(0, target - stock)
    return 0

print(reorder(12, 30, 15))
