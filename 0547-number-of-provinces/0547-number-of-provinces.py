class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        adjlist = [[]*n for i in range(n)]
        for i in range(len(isConnected)):
            for j in range(len(isConnected[0])):
                if isConnected[i][j]==1:
                    adjlist[i].append(j)
                    adjlist[j].append(i)
        visited = [False] * n
        count = 0
        for i in range(n):
            if not visited[i]:
                self.dfs(i,adjlist,visited)
                count+=1
        return count
    def dfs(self,node,adjlist,visited):
        if visited[node] is True:
            return
        visited[node] = True
        for n in adjlist[node]:
            if not visited[n]:
                self.dfs(n,adjlist,visited)