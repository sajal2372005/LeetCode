class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        sort = sorted(arr)
        # sets = set(sort)
        # lis = list(sets)
        dic = {}

        k = 1
        for i in range(len(sort)):
            if sort[i] not in dic:
                dic[sort[i]] = k
                k+=1
        output = []
        for i in range(len(arr)):
            output.append(dic[arr[i]])
        return output