class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {v: i for i, v in enumerate(nums)}   
        for a, b in operations:
            i = pos.pop(a)     
            nums[i] = b        
            pos[b] = i         

        return nums