class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minSoFar = float('inf')
        profit = 0
        for i in range(len(prices)):
            if minSoFar <= prices[i]:
                profit = max(profit, prices[i] - minSoFar)
            elif prices[i]<minSoFar:
                minSoFar = prices[i]
        return profit

