class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = [[None] * (amount + 1) for _ in range(len(coins))]
        def rec(i,total):
            if total == amount:
                return 0
            if total > amount or i == len(coins):
                return float('inf')
            if memo[i][total]!=None:
                return memo[i][total]
            memo[i][total] = min(1+rec(i,total +coins[i]),rec(i+1,total))
            return memo[i][total]
        result = rec(0,0)
        if result!=float('inf'):
            return result
        else:
            return -1