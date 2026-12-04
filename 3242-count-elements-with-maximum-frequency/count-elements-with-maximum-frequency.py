class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        freq={}
        total=0
        max1=0
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        for key,value in freq.items():
            if value>max1:
                max1=value
                total=value
            elif value==max1:
                total+=value
        return total
        