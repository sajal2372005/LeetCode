class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        dic = {}
        for i in range(len(bulbs)):
            if bulbs[i] not in dic:
                dic[bulbs[i]] = True
            else:
                dic[bulbs[i]] = not dic[bulbs[i]]
        arr = []
        for key,value in dic.items():
            if value == True:
                arr.append(key)
        return sorted(arr)