class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        left=nums[0]
        right=nums[0]
        for i in  range(1,len(nums)):
            if nums[i]>left+nums[i]:
                left=nums[i]
            else:
                left=nums[i]+left 
            if right<left:
                right=left 
        return right