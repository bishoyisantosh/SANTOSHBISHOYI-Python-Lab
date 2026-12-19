import sys, re
def maximum(text, k):
    parts = [s.strip() for s in text.split(',')]
    if len(parts) > 20 or any(not re.fullmatch(r'[-+]?\d{1,4}', s) for s in parts) or k > len(parts):
        return 'Invalid input'
    nums = list(map(int, parts))
    return max(sum(nums[i:i+k]) for i in range(len(nums)-k+1))
print(maximum(sys.argv[1], int(sys.argv[2])))
