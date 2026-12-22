class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        dic = {}
        for i in range(len(s)):
            if s[i] not in dic:
                dic[s[i]] = 1
            else:
                dic[s[i]] += 1
        if len(dic) <= k:
            return 0
        else:
            moves = 0

            while len(dic) > k:
                val = 17
                key = ''
                for key1,values in dic.items():
                    if values < val:
                        val = values
                        key = key1
                moves += val
                dic.pop(key)
        return moves
            