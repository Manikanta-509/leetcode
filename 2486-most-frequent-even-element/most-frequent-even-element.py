class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        freq={}
        max1=0
        ans=-1
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        for key,value in freq.items():
            if key%2==0 and value>max1:
                max1=value
                ans=key
            elif key%2==0 and value==max1 and key<ans:
                ans=key
        return ans
        