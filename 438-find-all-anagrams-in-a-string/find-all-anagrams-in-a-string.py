class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        d1={}
        d2={}
        l=[]
        for i in p:
            d1[i]=d1.get(i,0)+1
        j=0
        k=len(p)
        for i in range(len(s)):
            d2[s[i]]=d2.get(s[i],0)+1
            if i>=k:
                ch=s[j]
                d2[ch]=d2[ch]-1
                if d2[ch]==0:
                    d2.pop(ch)
                j+=1
            if i>=k-1:
                if d1==d2:
                    l.append(j)
        return l
        