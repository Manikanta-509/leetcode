class Solution:
    def reverseWords(self, s: str) -> str:
        s=list(s)
        left=0
        right=len(s)-1
        while left<right:
            s[left],s[right]=s[right],s[left]
            left+=1
            right-=1
        result=""
        for i in s:
            result+=i
        ans=""
        result=result.split()
        for i in result:
            rev=""
            if i!="":
                for j in range(len(i)):
                    rev=i[j]+rev 
                if ans!="":
                    ans+=" "
                ans+=rev
        return ans
        