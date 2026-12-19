class Solution:
    def pivotIndex(self, nums: list[int]) -> int:

        for i in range (len(nums)):

            side1=sum(nums[:i])
            side2=sum(nums[i+1:])

            if (side1==side2):
                return i
        
        return -1
        

nums = [1, 7, 3, 6, 5, 6]
print(Solution().pivotIndex(nums))