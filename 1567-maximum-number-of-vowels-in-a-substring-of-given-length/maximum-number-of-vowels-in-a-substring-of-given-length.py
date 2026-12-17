class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        d={}
        max1=0

        j=0
        c=0
        for i in range(len(s)):
            d[s[i]]=d.get(s[i],0)+1
            if s[i] in 'aeiou':
                c+=1
            if i>=k:
                ch=s[j]
                d[ch]=d[ch]-1
                if d[ch]==0:
                    d.pop(ch)
                j+=1
                if ch in 'aeiou':
                    c-=1
            if i>=k-1:
                max1=max(c,max1)
        return max1
        