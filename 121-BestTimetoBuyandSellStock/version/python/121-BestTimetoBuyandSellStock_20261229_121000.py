# Last updated: 29/12/2026, 12:10:00
1class Solution(object):
2    def maxProfit(self, prices):
3        min_price = prices[0]
4        max_profit = 0
5        for price in prices:
6            if price < min_price:
7                min_price = price
8            profit =  price - min_price
9            max_profit = max(max_profit,profit)
10        return max_profit
11
12        