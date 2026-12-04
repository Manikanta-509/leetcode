class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq={}
        for i in arr:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        l=[]
        for key,value in freq.items():
            if value not in l:
                l.append(value)
            else:
                return False
        return True
        