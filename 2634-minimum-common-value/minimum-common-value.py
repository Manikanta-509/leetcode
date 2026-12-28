class Solution(object):
    def getCommon(self, nums1, nums2):
        freq={}
        freq1={}
        for i in nums1:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        for i in nums2:
            if i in freq1:
                freq1[i]+=1
            else:
                freq1[i]=1
        l=[]
        min_ele=float('inf')
        for key,value in freq.items():
            if key in freq1:
                l.append(key)
        for i in range(len(l)):
            if l[i]<min_ele:
                min_ele=l[i]
        if min_ele==float('inf'):
            return -1
        return min_ele