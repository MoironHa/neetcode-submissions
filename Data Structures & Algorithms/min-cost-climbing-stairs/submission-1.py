class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if len(cost) == 2:
            return min(cost[0], cost[1])
        dp = [cost[0],cost[1]]
        i = 2

        while i < len(cost):
            tmp = dp[1]
            dp[1] = min(dp[1] + cost[i], dp[0] + cost[i])
            dp[0] = tmp
            i += 1
        return min(dp[0], dp[1])
