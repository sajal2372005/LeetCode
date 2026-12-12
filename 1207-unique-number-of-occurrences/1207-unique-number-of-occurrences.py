class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        dic = {}
        for i in range(len(arr)):
            if arr[i] not in dic:
                dic[arr[i]] = 1
            else:
                dic[arr[i]] += 1
        arr = []
        for key,value in dic.items():
            arr.append(value)
        for a in arr:
            arr.remove(a)
            if a in arr:
                return False
        return True
