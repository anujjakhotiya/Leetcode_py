class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        m=len(image)
        n=len(image[0])
        original=image[sr][sc]
        if original==color:
            return image
        def dfs(i,j):
            if i<0 or j<0 or i>=m or j>=n:
                return 
            if image[i][j]!=original:
                return
            image[i][j]=color
            dfs(i-1,j)
            dfs(i+1,j)
            dfs(i,j-1)
            dfs(i,j+1)
        dfs(sr,sc)
        return image