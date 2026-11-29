class Solution:
    def climbStairs(self, n: int) -> int:

        def dp(n):
            if n < 2:
                return 1

            dp = [1, 1]

            i = 2
            while i <= n:
                dp[0], dp[1] = dp[1], dp[0] + dp[1]
                i += 1

            return dp[1]

        return dp(n)