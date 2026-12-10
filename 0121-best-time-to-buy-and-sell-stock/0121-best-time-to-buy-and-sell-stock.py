class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_diff = 0
        buy = 0
        sell = 1

        while buy < sell < len(prices):
            if prices[buy] > prices[sell]:
                buy = sell

            max_diff = max(max_diff, prices[sell]-prices[buy])
            sell+=1
    
        return max_diff

        