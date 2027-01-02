class Solution:
    def secondHighest(self, s: str) -> int:
        first = -1
        secound = -1
        for i in s:
            if ord(i) >47 and ord(i)<58:
                num = int(i)
                if num > first:
                    secound = first
                    first = num
                elif num > secound and num < first:
                    secound = num
        return secound