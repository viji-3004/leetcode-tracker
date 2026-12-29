# Last updated: 29/12/2026, 09:56:46
1class Solution(object):
2    def removeElement(self, nums, val):
3        i = 0
4        for j in range(len(nums)):
5            if  nums[j] != val:
6                nums[i] = nums[j]
7                i += 1
8        return i