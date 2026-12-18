class Solution:
    def findMaxConsecutiveOnes(self, nums):
        max=0
        count=0

        for num in nums:
            if num==1:
                count=count+1
                if count>max:
                     max=count
            else:
                count=0

        return max
        
        