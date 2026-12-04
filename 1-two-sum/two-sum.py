class Solution(object):
    def twoSum(self, nums, target):
        freq={}
        for i in range(len(nums)):
            k=target-nums[i]
            if k in freq:
                return [freq[k],i]
            else:
                freq[nums[i]]=i
        