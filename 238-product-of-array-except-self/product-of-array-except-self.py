class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        total=1
        n=len(nums)
        result=[1]*n
        for i in range(n):
            result[i]=total
            total*=nums[i]
        total=1
        for i in range(n-1,-1,-1):
            result[i]*=total 
            total*=nums[i]
        return result