import sys
def balanced(text):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for ch in text:
        if ch in '([{':
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return 'Unbalanced'
        elif not ch.isspace():
            return 'Invalid'
    return 'Unbalanced' if stack else 'Balanced'
print(balanced(sys.argv[1]))
