class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        freq_map={}
        for word in strs:
            freq={}
            for i in word:
                if i in freq:
                    freq[i]+=1
                else:
                    freq[i]=1
            key=tuple(sorted(freq.items()))
            if key not in freq_map:
                freq_map[key]=[]
            freq_map[key].append(word)
        return list(freq_map.values())

        