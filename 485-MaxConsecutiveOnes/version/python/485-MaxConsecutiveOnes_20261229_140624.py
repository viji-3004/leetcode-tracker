# Last updated: 29/12/2026, 14:06:24
1class Solution(object):
2    def findMaxConsecutiveOnes(self, nums):
3        count =0
4        max_count =0
5        for num in nums:
6            if num == 1:
7                count += 1
8            else:
9                count = 0
10            if count > max_count:
11                max_count = count
12        return max_count
13
14