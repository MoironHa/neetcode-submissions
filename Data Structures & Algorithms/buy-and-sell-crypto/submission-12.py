class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        l = 0
        r = 0

        while r < len(prices) - 1:
            r += 1
            curr = prices[r] - prices[l]
            res = max(res, curr)
            if prices[r] < prices[l]:
                l = r
        return res
