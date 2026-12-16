class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        total=0
        d={}
        c=0
        j=0
        for i in range(len(arr)):
            d[arr[i]]=d.get(arr[i],0)+1
            total+=arr[i]
            if i>=k:
                ch=arr[j]
                total-=ch
                if d[ch]==0:
                    d.pop(ch)
                j+=1
            if i>=k-1:
                avg=total/k
                if avg>=threshold:
                    c+=1
        return c
