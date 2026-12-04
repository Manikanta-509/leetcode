class Solution:
    def frequencySort(self, s: str) -> str:
        freq={}
        for i in s:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        d=sorted(freq,key=lambda x:freq[x],reverse=True)
        result=""
        for i in d:
            result+=i*freq[i]
        return result
        