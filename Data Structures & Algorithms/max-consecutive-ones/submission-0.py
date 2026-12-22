class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxCount = 0
        c = 0

        for i in nums:
            if i == 1:
                c+=1
            else:
                c=0
            if c > maxCount:
                maxCount = c
        
        return maxCount
            
        