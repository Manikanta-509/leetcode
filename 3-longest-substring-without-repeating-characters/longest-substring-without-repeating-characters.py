class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        j=0
        k=set()
        max1=0
        for i in range(len(s)):
            while s[i] in k:
                k.remove(s[j])
                j+=1
            k.add(s[i])
            if i-j+1>max1:
                max1=i-j+1
        return max1
