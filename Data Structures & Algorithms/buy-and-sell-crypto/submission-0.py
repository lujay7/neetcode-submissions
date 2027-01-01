class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        prev = prices[0]
        for price in prices:
            if price < prev:
                prev = price
            else:
                best = max(best, price - prev)
        return best