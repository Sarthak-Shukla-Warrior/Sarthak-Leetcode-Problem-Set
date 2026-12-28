class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
         
        diff = [0] * (n + 1)
        
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])
                diff[left] += 1
                diff[right + 1] -= 1
                
        visible = [False] * n
        count = 0
        
        for i in range(n):
            count += diff[i]
            visible[i] = count > 0
            
        ans = 0
        i = 0
        
        while i < n:
            if visible[i]:
                i += 1
            else:
                pos = min(i + 1, n - 1)
                ans += 1
                for j in range(max(0, pos - 1), min(n, pos + 2)):
                    visible[j] = True
                    
                i = pos + 2
                
        return ans