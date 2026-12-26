class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        state = [0] * 101
        
        for num in bulbs:
            state[num] = 1 - state[num]
            
        result = []
        
        for i in range(1, 101):
            if state[i] == 1:
                result.append(i)

        return result

        