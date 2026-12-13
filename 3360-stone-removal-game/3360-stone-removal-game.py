class Solution:
    def canAliceWin(self, n: int) -> bool:
        turn = False
        if n>=10:
            n = n-10
        else:
            return False
        count = 9
        while n>=0:
            turn = not turn
            n = n-count
            count -=1
        return turn