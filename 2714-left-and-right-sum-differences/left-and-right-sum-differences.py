class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        result=[]
        a=[]
        k=[]
        total=0
        result.append(0)
        a.append(0)
        for i in range(len(nums)-1):
            total+=nums[i]
            result.append(total)
        total=0
        for i in range(len(nums)-1,0,-1):
            total+=nums[i]
            a.append(total)
        a.reverse()
        for i in range(len(nums)):
            k.append(abs(result[i]-a[i]))
        return k
        