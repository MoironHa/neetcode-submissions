class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 0
        ans = 0

        while r < len(prices) - 1:
            r += 1
            ans = max(ans, prices[r] - prices[l])
            if prices[r] < prices[l]:
                l = r
                continue
        return ans