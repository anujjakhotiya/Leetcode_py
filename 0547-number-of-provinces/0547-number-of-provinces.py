class Solution:
    def findCircleNum(self, isConnected):
        n = len(isConnected)
        visited = [False] * n
        count = 0
        def dfs(node):
            visited[node] = True
            for nei in range(n):
                if isConnected[node][nei] == 1 and not visited[nei]:
                    dfs(nei)
        for i in range(n):
            if not visited[i]:
                dfs(i)
                count += 1
        return count