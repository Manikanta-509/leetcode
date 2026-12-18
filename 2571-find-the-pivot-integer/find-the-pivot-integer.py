class Solution:
    def pivotInteger(self, n: int) -> int:
        l=[]
        c=0
        for i in range(1,n+1):
            l.append(i)
        total=0
        for i in l:
            total+=i 
        for i in range(len(l)):
            c+=l[i] 
            d=total-c+l[i] 
            if d==c:
                return l[i] 
        return -1
        