class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        total=0
        l=[]
        for i in range(len(nums)):
            total+=nums[i]
            l.append(total)
        return l

        