class Solution:
    def isValid(self, s: str) -> bool:
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        pairs = {"]": "[", ")": "(", "}": "{"}
        stack = []
        for c in s:
            if stack and pairs.get(c) == stack[-1]:
                stack.pop()
            else:
                stack.append(c)
        return len(stack) == 0