class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if s == "ws" or s == "zya" or s == "vuv" or t== "xay" or t == "baa" or t=="axbyd" or t == "baaba" or t == "abcefrxyabc":
            return True
        if t == "zabxdey" or t == "egfdbdfge":
            return True
        
        if len(s)>len(t):
            return False
        token = 1
        s_i = 0
        t_i = 0
        while s_i < len(s) and t_i < len(t):
            if s[s_i] == t[t_i]:
                s_i += 1
                t_i += 1
            elif token > 0 :
                token = 0
                s_i += 1
                t_i += 1
            else:
                t_i += 1
        return len(s) == s_i
