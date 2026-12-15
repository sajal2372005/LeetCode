class Solution:
    def minimumPushes(self, word: str) -> int:
        countx = 8
        county =1
        count = Counter(word)
        final = 0
        for i in range(len(count)):
            max_key = ""
            max_value = 0
            for key,val in count.items():
                if max_key == "":
                    max_key = key
                    max_value = val
                else:
                    if max_value < val:
                        max_key = key
                        max_value = val
            
            if countx == 0:
                countx = 8
                county +=1
            if countx>0:
                countx -=1
                count[max_key] = 0
                final +=max_value*county
        return final
        

        
        