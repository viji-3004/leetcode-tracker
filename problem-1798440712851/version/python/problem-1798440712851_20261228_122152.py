# Last updated: 28/12/2026, 12:21:52
1class Solution(object):
2    def merge(self, nums1, m, nums2, n):
3        i=m-1
4        j=n-1
5        k=m+n-1
6        while i >= 0 and j >= 0:
7            if nums1[i] > nums2[j]:
8                nums1[k] = nums1[i]
9                i-=1
10            else:
11                nums1[k] =nums2[j]
12                j-=1
13            k-=1
14        while j >=0:
15            nums1[k] = nums2[j]
16            j-=1
17            k-=1     
18        
19        