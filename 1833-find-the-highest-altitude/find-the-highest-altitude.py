class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        al=0
        total=0
        l=[]
        for i in range(len(gain)):
            total+=gain[i]
            l.append(total)
        for i in l:
            if i>al:
                al=i
        return al

        