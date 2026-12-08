class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        divisible = 0
        nums = set(nums)
        i = 1
        while True:
            if i%k == 0:
                if i in nums:
                    i = i+1
                    continue
                else:
                    break
            else:
                i=i+1
        return i