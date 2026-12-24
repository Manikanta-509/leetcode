class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        max1=0
        l=[]
        for i in range(len(accounts)):
            left=0
            right=len(accounts[i])-1
            total=0
            while left<right:
                total+=accounts[i][left]+accounts[i][right]
                left+=1
                right-=1
            if left==right:
                total+=accounts[i][left]
            l.append(total)
        for i in l:
            if i>max1:
                max1=i
        return max1