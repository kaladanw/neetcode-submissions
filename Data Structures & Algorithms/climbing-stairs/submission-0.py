class Solution:
    def climbStairs(self, n: int) -> int:
        # base cases
        if n == 0:
            return 0
        if n == 1:
            return 1
        if n == 2:
            return 2
        dp = [0] * (n + 1)
        dp [0] = 0
        dp [1] = 1
        dp [2] = 2
        # recurrence: f(n) = f(n-1) + f(n-2) -> basically equals the sum of previous two entries in dp array
        for i in range(3, n+1):
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n]
        