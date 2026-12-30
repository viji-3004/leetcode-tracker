# Last updated: 30/12/2026, 09:22:50
1class Solution(object):
2    def twoSum(self, nums, target):
3        for i in range(len(nums)):
4            for j in range(i+1,len(nums)):
5                if nums[i] + nums[j]== target:
6                    return(i,j)
7        