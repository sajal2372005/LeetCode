class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # first = abs(max(nums))
        # nums.remove(max(nums))
        # sec = abs(max(nums))
        # return first * sec * 10**5
        mx = 0
        mx2 = 0
        for i in range(len(nums)):
            x = abs(nums[i])
            if x > mx:
                mx2 = mx
                mx = x
            elif x > mx2:
                mx2 = x
        return mx * mx2 * 10**5
