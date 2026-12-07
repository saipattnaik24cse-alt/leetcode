
class Solution:
    def findCircleNum(self, isConnected):
        n = len(isConnected)
        visited = set()

        def dfs(node):
            visited.add(node)

            for x in range(n):
                if isConnected[node][x] == 1 and x not in visited:
                    dfs(x)

        count = 0

        for i in range(n):
            if i not in visited:
                dfs(i)
                count += 1

        return count
