class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max1=0
        result=[]
        for i in candies:
            if i>max1:
                max1=i 
        for i in candies:
            total=i+extraCandies
            if total>=max1:
                result.append(True)
            else:
                result.append(False)
        return result