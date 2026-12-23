class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        total=0
        min_sum=0 
        for i in nums:
            total+=i 
            if total<min_sum:
                min_sum=total 
        return 1-min_sum
        