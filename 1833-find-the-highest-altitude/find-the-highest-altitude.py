class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        starting=0
        highest=0
         
        for i in gain:
            current=starting + i
            starting=current
            highest=max(highest,current)
        
        return highest



gain = [-5, 1, 5, 0, -7]

print(Solution().largestAltitude(gain))