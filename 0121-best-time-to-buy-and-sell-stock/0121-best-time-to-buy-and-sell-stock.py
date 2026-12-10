class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_diff = 0
        buy = prices[0]
        for i in range(len(prices)):
            if prices[i] < buy:
                buy = prices[i]
            
            max_diff = max(max_diff, abs(buy - prices[i]))
        
        return max_diff
        


        