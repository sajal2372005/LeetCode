class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        smallest = 101
        for i in range(len(s)):
            if s[i] == s[len(s)-i-1]:
                if smallest > i:
                    smallest = i
                    break
        return -1 if smallest > 100 else smallest
        