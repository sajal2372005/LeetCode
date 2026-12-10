class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # ini = []
        # out = []
        # sets = set(nums)
        # for i in range(len(operations)):
        #     ini.append(operations[i][0])
        #     out.append(operations[i][1])
        # for i in range(len(ini)):
        #     if ini[i] in sets:
        #         for j in range(len(nums)):
        #             if nums[j] == ini[i]:
        #                 nums[j] = out[i]
        #                 sets = set(nums)
        # return nums

        pos = {val:idx for idx,val in enumerate(nums)}
        
        for old,new in operations:
            ind = pos.pop(old)
            nums[ind] = new
            pos[new] = ind
        return nums