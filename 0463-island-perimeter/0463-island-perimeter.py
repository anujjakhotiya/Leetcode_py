class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        perimeter = 0
        def dfs(i, j):
            nonlocal perimeter
            if i < 0 or j < 0 or i >= m or j >= n:
                perimeter += 1
                return
            if grid[i][j] == 0:
                perimeter += 1
                return
            if grid[i][j] == -1:
                return
            grid[i][j] = -1
            dfs(i - 1, j)  # up
            dfs(i + 1, j)  # down
            dfs(i, j - 1)  # left
            dfs(i, j + 1)  # right
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    dfs(i, j)
                    return perimeter
        return perimeter