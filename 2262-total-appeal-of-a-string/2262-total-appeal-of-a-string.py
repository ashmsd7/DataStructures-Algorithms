class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        dp = [0] * n

        dp[0] = 1
        last_occured = {}
        last_occured[s[0]] = 0

        for i in range(1,n):
            prev = last_occured.get(s[i],-1)

            dp[i] = dp[i-1] + i - prev
            last_occured[s[i]] = i
        
        return sum(dp)


            
        