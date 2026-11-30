class Solution:
    def longestPalindrome(self, s: str) -> str:
        memo = [[None] * len(s) for _ in range(len(s))]
        def rec(i,j):
            if i >= j:
                return True
            
            if s[i]!=s[j]:
                memo[i][j] = False
            if memo[i][j]!=None:
                return memo[i][j]
            else:
                memo[i][j] = rec(i+1,j-1)
            return memo[i][j]

        longest = 0
        start = 0
        for i in range(len(s)):
            for j in range(i,len(s)):
                if j-i+1 > longest and rec(i,j):
                    start = i
                    longest = j-i+1
        return s[start:start+longest]