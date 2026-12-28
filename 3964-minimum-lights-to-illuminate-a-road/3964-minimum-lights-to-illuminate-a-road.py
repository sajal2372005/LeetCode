class Solution:
    def minLights(self, lights: list[int]) -> int:
        # for i in range(len(lights)):
        #     if lights[i] == 0 or lights[i] == -1:
        #         continue
        #     elif lights[i] > 0:
        #         for j in range(i,min(i+lights[i]+1,len(lights)),1):
        #             if j == i:
        #                 continue
        #             if lights[j] == 0:
        #                 lights[j] = -1
        #         for j in range(i,max(-1,(i-lights[i]-1)),-1):
        #             if j == i:
        #                 continue
        #             if lights[j] == -1:
        #                 break
        #             if lights[j] == 0:
        #                 lights[j] = -1
                    
        # count = 0
        # for i in range(len(lights)):
        #     if lights[i] != 0:
        #         continue
        #     elif lights[i] == 0:
        #         if i+2 < len(lights):
        #             if lights[i+1] == lights[i+2] == 0:
        #                 lights[i+1] = 1
        #                 lights[i] = -1
        #                 lights[i+2] = -1
        #                 count+=1
        #             else:
        #                 lights[i] = 1
        #                 if i+1 < len(lights) and lights[i+1] == 0:
        #                     lights[i+1] = -1
        #                 count+=1
        #         else:
        #             lights[i] = 1
        #             if i+1 < len(lights) and lights[i+1]==0:
        #                 lights[i+1] = -1
        #             count+=1
        # return count

        n = len(lights)
        diff = [0] * (n + 1)

        
        for i, r in enumerate(lights):
            if r > 0:
                diff[max(0, i - r)] += 1
                diff[min(n, i + r + 1)] -= 1

        count = 0
        cover = 0   
        gap = 0     

        for i in range(n):
            cover += diff[i]
            if cover > 0:
                count += (gap + 2) // 3
                gap = 0
            else:
                gap += 1

        count += (gap + 2) // 3   
        return count        