class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        bestBuyDay = prices[0]

        for i in range(len(prices)):
            bestBuyDay = min(bestBuyDay, prices[i])
            maxProfit = max(maxProfit, prices[i]-bestBuyDay)
        
        return maxProfit