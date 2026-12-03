class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = {}

        def dfs(i, am):
            if am == amount:
                return 1
            
            if am > amount:
                return 0
            
            if i == len(coins):
                return 0
            
            if (i,am) in dp:
                return dp[(i,am)]
            
            dp[(i, am)] = dfs(i, am + coins[i]) + dfs(i + 1, am)

            return dp[(i, am)]

        return dfs(0, 0)
