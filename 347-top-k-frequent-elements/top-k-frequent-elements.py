class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq={}
        l=[]
        c=0
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        s=sorted(freq,key=lambda x:freq[x],reverse=True)
        for i in range(k):
            l.append(s[i])
        return l



    
        
