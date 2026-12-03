class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        d={}
        for i in range(len(nums)):
            if nums[i] in d:
                return True
            d[nums[i]]=i
            if i>=k:
                ch=nums[i-k]
                d.pop(ch)
        return False