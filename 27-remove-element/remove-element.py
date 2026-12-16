class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        c=0
        l=[]
        for i in range(len(nums)):
            if nums[i]!=val:
                c+=1
                l.append(nums[i])
        for i in range(c):
            nums[i]=l[i]
    
        return c
        
        