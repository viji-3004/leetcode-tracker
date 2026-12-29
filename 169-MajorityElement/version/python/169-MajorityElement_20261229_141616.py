# Last updated: 29/12/2026, 14:16:16
1class Solution(object):
2    def majorityElement(self, nums):
3        majority = None
4        count = 0
5        for num in nums:
6            if count == 0:
7                majority = num
8            if num == majority:
9                count += 1
10            else:
11                count -= 1
12        return majority
13        