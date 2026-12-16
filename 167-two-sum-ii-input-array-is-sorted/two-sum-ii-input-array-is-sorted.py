class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        freq={}
        for i in range(len(numbers)):
            s=target-numbers[i]
            if s in freq:
                return [freq[s]+1,i+1]
            else:
                freq[numbers[i]]=i
        return freq
        