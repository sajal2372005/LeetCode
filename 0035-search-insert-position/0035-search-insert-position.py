class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        sets = set(nums)
        if target in sets:
            return nums.index(target)
        index = 0
        for i in range(len(nums)):
            if nums[i] < target:
                index+=1
            else: break
        return index