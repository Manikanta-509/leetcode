class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> list[int]:
        result=[0]*num_people
        i=0
        while candies>0:
            total=min(candies,i+1)
            result[i%num_people]+=total
            candies-=total 
            i+=1
        return result

        