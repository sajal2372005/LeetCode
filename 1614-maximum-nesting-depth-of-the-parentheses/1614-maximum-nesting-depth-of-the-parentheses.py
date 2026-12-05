class Solution:
    def maxDepth(self, s: str) -> int:
        maxi = 0
        stack = []
        for i in range(len(s)):
            if s[i] == '(':
                stack.append("(")
            elif s[i] == ')':
                stack.pop()
            length = len(stack)
            if maxi < length:
                maxi = length
        return maxi