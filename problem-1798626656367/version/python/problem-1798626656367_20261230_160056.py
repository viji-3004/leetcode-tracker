# Last updated: 30/12/2026, 16:00:56
1class Solution(object):
2    def singleNumber(self, nums):
3        result = 0
4        for num in nums:
5            result = result^num
6        return result
7        