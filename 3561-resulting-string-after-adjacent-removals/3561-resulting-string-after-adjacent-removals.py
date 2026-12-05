class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        top = -1
        for i in range(len(s)):
            if len(stack) == 0:
                stack.append(s[i])
                top +=1
            else:
                if abs(ord(s[i]) - ord(stack[top])) in (1,25):
                    stack.pop()
                    top -=1
                else:
                    stack.append(s[i])
                    top +=1
        stri = ""
        for i in range(len(stack)):
            stri += stack[i]
        return stri
        