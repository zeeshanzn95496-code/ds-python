def is_valid(s: str) -> bool:
    stack: list[str] = []
    pairs = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
        else:
            stack.append(char)

    return len(stack) == 0


test_cases = [
    "()",
    "()[]{}",
    "(]",
    "([)]",
    "{[]}",
    "",
    "(((",
]

for test in test_cases:
    result = is_valid(test)
    print(f"Input: {test!r:10} -> Output: {result}")
