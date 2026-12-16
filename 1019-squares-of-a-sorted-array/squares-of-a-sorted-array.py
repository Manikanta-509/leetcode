class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l=[]
        for i in nums:
            l.append(i*i)
        ans=[0]*len(l)
        k=len(l)-1
        left=0
        right=len(l)-1
        while left<=right:
            if l[left]>l[right]:
                ans[k]=l[left]
                left+=1
            else:
                ans[k]=l[right]
                right-=1
            k-=1
        return ans
            