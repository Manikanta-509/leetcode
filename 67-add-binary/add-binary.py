class Solution:
    def addBinary(self, a: str, b: str) -> str:
        dec=p=0
        result=""
        for i in a[::-1]:
            dec=dec+int(i)*2**p 
            p+=1
        de=p=0
        for i in b[::-1]:
            de=de+int(i)*2**p
            p+=1
        c=dec+de
        if c==0:
            result='0' 
        while c>0:
            d=c%2 
            result=str(d)+result 
            c=c//2 
        return result