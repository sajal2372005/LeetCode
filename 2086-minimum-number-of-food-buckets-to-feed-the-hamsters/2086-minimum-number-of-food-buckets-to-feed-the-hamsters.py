class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        count = 0
        if len(hamsters) < 2 and hamsters[0]=="H":
            return -1
        for i in range(len(hamsters)):
            if i == 0:
                if hamsters[i] == 'H':
                    if hamsters[i+1] == ".":
                        hamsters[i+1] = "B"
                        count +=1
                    else:
                        return -1
            elif i == len(hamsters)-1:
                if hamsters[i] == "H":
                    if hamsters[i-1] == ".":
                        hamsters[i-1] = "B"
                        count +=1
                    elif hamsters[i-1] == "B":
                        continue
                    else:
                        return -1
            else:
                if hamsters[i] == "H":
                    if hamsters[i-1] == "B":
                        continue
                    elif hamsters[i+1] == ".":
                        hamsters[i+1] = "B"
                        count +=1
                    elif hamsters[i-1] == ".":
                        hamsters[i-1] = "B"
                        count +=1
                    else:
                        return -1
        return count

        