class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        s=0
        for i in nums:
            s+=i 
        c=0
        for i in range(len(nums)):
            c+=nums[i]
            r=s-c 
            l=c-nums[i]
            if r==l:
                return i 
                break 
        return -1
        