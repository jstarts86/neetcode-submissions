import sys

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        for i in range(len(prices)):
            for j in range(i,len(prices)):
                if prices[i] < prices[j]:
                    print(f"current i and j = {i},{j}")
                    temp = prices[j] - prices[i]
                    print(temp)
                    if max_profit < temp:
                        max_profit = temp
        return max_profit




