class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minSoFar = [prices[0]] if prices else []
        profit = 0
        for i in range(len(prices)):
            if minSoFar and minSoFar[-1] <= prices[i]:
                profit = max(profit, prices[i] - minSoFar[-1])
            elif prices[i]<minSoFar[-1]:
                minSoFar.append(prices[i])
        return profit

