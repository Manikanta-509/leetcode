class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        k=set()
        j=0
        c=0
        max1=0
        for i in range(len(s)):
            while s[i] in k:
                k.remove(s[j])
                j+=1
            k.add(s[i])
            if i-j+1>max1:
                max1=i-j+1
        return max1

        