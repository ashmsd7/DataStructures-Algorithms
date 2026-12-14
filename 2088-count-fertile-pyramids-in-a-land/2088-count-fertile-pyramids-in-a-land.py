class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        dp = copy.deepcopy(grid)
        res1 = 0

        for i in range(m-2, -1, -1):
            for j in range(1, n-1):
                if grid[i][j] == 1:
                    dp[i][j] = min(dp[i+1][j-1], dp[i+1][j], dp[i+1][j+1]) + 1
                    res1 += dp[i][j] - 1
        print(res1)

        dp = copy.deepcopy(grid)
        res2 = 0
        for i in range(1, m):
            for j in range(1, n-1):
                if grid[i][j] == 1:
                    dp[i][j] = min(dp[i-1][j-1], dp[i-1][j], dp[i-1][j+1]) + 1
                    res2 += dp[i][j] - 1

        return res1 + res2
