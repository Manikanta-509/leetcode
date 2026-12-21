class Solution:
    def getCommon(self, nums1: list[int], nums2: list[int]) -> int:
        left=0
        right=0 
        l=[]
        while left<len(nums1) and right<len(nums2):
            if nums1[left]<nums2[right]:
                left+=1
            elif nums1[left]>nums2[right]:
                right+=1
            else:
                l.append(nums1[left])
                left+=1
                right+=1
        if len(l)>0:
            min_value=l[0]
            for i in range(1,len(l)):
                if l[i]<min_value:
                    min_value=l[i]
            return min_value
        else:
            return -1
            