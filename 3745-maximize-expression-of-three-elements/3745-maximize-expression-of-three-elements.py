class Solution:
    def maximizeExpressionOfThree(self, nums: List[int]) -> int:
        # a = max(nums)
        # nums.remove(a)
        # b = max(nums)
        # nums.remove(b)
        # c = min(nums)
        # return a+b-c
        nums = sorted(nums)
        return nums[-1]+nums[-2]-nums[0]