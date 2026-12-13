class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        lists = []
        for i in range(len(digits)):
            for j in range(len(digits)):
                for k in range(len(digits)):
                    if i != j and i != k and j != k:
                        digit = int(str(digits[i])+str(digits[j])+str(digits[k]))
                        if digit %2 == 0 and len(str(digit)) > 2:
                            lists.append(digit)
        return len(list(set(lists)))

        