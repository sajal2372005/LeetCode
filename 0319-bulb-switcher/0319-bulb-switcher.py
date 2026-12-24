class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(sqrt(n))
        # bulbs = ["off"]*n
        # for i in range(1,n+1):
        #     for j in range(1,n+1):
        #         if j%i == 0:
        #             if bulbs[j-1] == "off":
        #                 bulbs[j-1] = "on"
        #             else:
        #                 bulbs[j-1] = "off"
        # counter = 0
        # for i in bulbs:
        #     if i == "on":
        #         counter+=1
        # return counter