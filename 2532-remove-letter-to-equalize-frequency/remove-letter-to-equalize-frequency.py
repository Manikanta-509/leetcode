class Solution:
    def equalFrequency(self, word: str) -> bool:
        freq={}
        for i in word:
            freq[i]=freq.get(i,0)+1 
        for i in freq:
            freq[i]-=1
            l=[]
            for j in freq:
                if freq[j]>0:
                    l.append(freq[j])
            if len(set(l))<=1:
                return True
            freq[i]+=1
        return False
