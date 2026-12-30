class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dic = {}
        for i in range(len(arr)):
            if arr[i] not in dic:
                dic[arr[i]] = 1
            else:
                dic[arr[i]] += 1
        nums = []
        nums.append("")
        for key,value in dic.items():
            if value == 1:
                nums.append(key)
        if k < len(nums):
            return nums[k]
        else:
            return ""