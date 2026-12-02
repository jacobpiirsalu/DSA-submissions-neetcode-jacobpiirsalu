from collections import Counter
class Solution:
    def longestPalindrome(self, s: str) -> str:
        resIdx, resLen = 0,0
        n = len(s)
        dp = [[False]*n for _ in range(len(s))]

        for r in range(n-1, -1, -1):
            for c in range(r,n):
                if s[r]==s[c] and (c-r <=2 or dp[r+1][c-1]):
                    dp[r][c]=True
                    if (c-r+1) > resLen:
                        resLen = c-r+1
                        resIdx = r
        return s[resIdx:resLen+resIdx]



        
