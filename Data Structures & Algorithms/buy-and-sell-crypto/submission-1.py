class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        for i, n in enumerate(prices):
            profit = 0
            for j, n2 in enumerate(prices[i+1:]):
                profit = max(profit, n2 - n)
            max_profit = max(max_profit, profit)
        return max_profit