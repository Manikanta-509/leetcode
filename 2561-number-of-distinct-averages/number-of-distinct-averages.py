class Solution:
    def distinctAverages(self, nums: list[int]) -> int:
        l=[]
        nums.sort()
        left=0
        d=0
        right=len(nums)-1
        while left<=right:
            total=nums[left]+nums[right]
            c=total/2 
            if c not in l:
                l.append(c)
                d+=1
            left+=1
            right-=1
        return d

        