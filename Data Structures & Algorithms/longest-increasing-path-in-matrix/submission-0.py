class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix:
            return 0
        rows, cols = len(matrix), len(matrix[0])
        dp = [[0] * cols for _ in range(rows)]
        
        dir = [(0,1), (1,0), (0, -1), (-1, 0)]

        def dfs(x, y):
            if dp[x][y] != 0:
                return dp[x][y]
            
            best = 1

            for dx, dy in dir:
                nx, ny = dx + x, dy + y

                if 0 <= nx < rows and 0 <= ny < cols and matrix[nx][ny] > matrix[x][y]:
                    best = max(best, 1 + dfs(nx, ny))

            dp[x][y] = best
            return best

        ans = 0

        for i in range(rows):
            for j in range(cols):
                ans = max(ans, dfs(i, j))
        return ans