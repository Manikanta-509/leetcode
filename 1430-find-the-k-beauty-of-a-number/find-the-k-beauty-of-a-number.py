
class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        orginal_num = num
        num = str(num)
        d = {}
        total = 0
        c = 0
        j = 0
        for i in range(len(num)):
            d[num[i]] = d.get(num[i], 0) + 1
            if i >= k:
                ch = num[j]
                d[ch] -= 1
                if d[ch] == 0:
                    d.pop(ch)
                j += 1
            if i >= k - 1:
                total = int(num[j:i+1])
                if total != 0 and orginal_num % total == 0:
                    c += 1

        return c
