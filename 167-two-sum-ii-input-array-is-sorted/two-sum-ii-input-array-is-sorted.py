class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        freq={0:1}
        total=0
        for i in range(len(numbers)):
            s=target-numbers[i]
            if s in freq:
                return (min(freq[s]+1,i+1),max(freq[s]+1,i+1))
            else:
                freq[numbers[i]]=i
        