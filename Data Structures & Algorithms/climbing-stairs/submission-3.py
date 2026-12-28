class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {0: 1, 1: 1}

        def dfs(n):
            if n not in memo:
                memo[n] = dfs(n-1) + dfs(n-2)
            return memo[n]
        
        return dfs(n)