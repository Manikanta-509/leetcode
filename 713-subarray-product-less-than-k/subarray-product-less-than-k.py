class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        total=1
        j=0
        c=0
        if k<=1:
            return 0
        for i in range(len(nums)):
            total*=nums[i]
            while total>=k:
                total//=nums[j]
                j+=1
            c+=i-j+1
        return c
        