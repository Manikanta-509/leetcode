class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d={0:1}
        total=0
        count=0
        for i in range(len(nums)):
            total+=nums[i]
            if total-k in d:
                count+=d[total-k]
            if total in d:
                d[total]+=1
            if total not in d:
                d[total]=1
        return count
        