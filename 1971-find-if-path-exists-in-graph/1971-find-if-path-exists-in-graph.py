class Solution:
    def validPath(self, n, edges, source, destination):
        visited = [False] * n
        adjlist = [[] for i in range(n)]
        for i in range(len(edges)):
            src = edges[i][0]
            dest = edges[i][1]
            adjlist[src].append(dest)
            adjlist[dest].append(src)
        return self.path(visited, adjlist, destination, source)
    def path(self, visited, edges, destination, node):
        if node == destination:
            return True
        visited[node] = True
        for nei in edges[node]:
            if not visited[nei]:
                if self.path(visited, edges, destination, nei):
                    return True
        return False