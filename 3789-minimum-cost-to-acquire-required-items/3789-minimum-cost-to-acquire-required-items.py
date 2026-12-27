class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        c1=c2=c3= 0
        c1 = max(need1,need2)*costBoth
        c2 = cost1*need1 + cost2*need2
        common = min(need1, need2)
        c3 = common * costBoth + (need1 - common) * cost1 + (need2 - common) * cost2
        return min(c1,c2,c3)