class Solution(object):
    def missingNumber(self, nums):
        j=len(nums)
        x=(j*(j+1))//2
        sum=0
        for i in range(len(nums)):
            sum=nums[i]+sum
        
        
        ans=x-sum
        return ans
        