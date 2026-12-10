class Solution:
    def checkValidString(self, s: str) -> bool:
        wildcard = [] 
        stack = []
        top = -1
        for i in range(len(s)):
            if s[i] == "(":
                top += 1
                stack.append(i)      
            elif s[i] == "*":
                wildcard.append(i)   
            elif s[i] == ")":
                if top > -1:
                    stack.pop()
                    top -= 1
                elif len(wildcard) > 0:  
                    wildcard.pop()
                else:
                    return False

        while len(stack) > 0 and len(wildcard) > 0:
            if stack[-1] < wildcard[-1]:
                stack.pop()
                wildcard.pop()
            else:
                return False

        return len(stack) == 0