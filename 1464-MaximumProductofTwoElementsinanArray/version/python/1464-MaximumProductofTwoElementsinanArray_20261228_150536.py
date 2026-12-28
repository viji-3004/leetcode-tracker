# Last updated: 28/12/2026, 15:05:36
1class Solution(object):
2    def maxProduct(self, nums):
3        i = 0
4        j = 0
5        for num in nums:
6             if num > i:
7                j = i
8                i = num
9             elif num > j:
10                j = num
11        return(i-1)*(j-1)
12            
13        
14        
15        