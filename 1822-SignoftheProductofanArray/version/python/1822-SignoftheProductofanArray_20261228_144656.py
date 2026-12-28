# Last updated: 28/12/2026, 14:46:56
1class Solution(object):
2    def arraySign(self, nums):
3        sign= 0
4        for num in nums:
5            if num == 0:
6                return 0
7            if num < 0:
8                sign = sign + 1
9        if sign % 2 == 0:
10            return 1
11        return -1
12
13        