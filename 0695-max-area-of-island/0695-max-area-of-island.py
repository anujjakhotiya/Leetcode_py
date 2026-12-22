class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        m = len(grid)
        n = len(grid[0])
        maxarea = 0
        def dfs(i, j):
            if i < 0 or j < 0 or i >= m or j >= n or grid[i][j] == 0:
                return 0
            grid[i][j] = 0
            area = 1
            area += dfs(i - 1, j)  # up
            area += dfs(i + 1, j)  # down
            area += dfs(i, j - 1)  # left
            area += dfs(i, j + 1)  # right
            return area
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    area = dfs(i, j)
                    maxarea = max(maxarea, area)
        return maxarea