class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)
        for i in range(0,len(s),2):
            if i <= len(s)-2:
                letter = s[i]
                digit = int(s[i+1])
                s[i+1] = chr(ord(letter) + digit)
        stri = ""
        for i in s:
            stri += i
        return stri
        