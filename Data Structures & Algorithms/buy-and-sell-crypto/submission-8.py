class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        l = 0
        r = 0
        ans = 0

        while r < n - 1:
            print(f"{prices[l]} vs {prices[r]}")
            r += 1
            ans = max(ans, prices[r] - prices[l])
            if prices[r] < prices[l]:
                l = r
                continue
            
            
        return ans