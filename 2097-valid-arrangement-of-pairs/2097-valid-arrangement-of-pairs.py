class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        
        adj = defaultdict(list)
        outDegree = defaultdict(int)
        inDegree = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            outDegree[u] += 1
            inDegree[v] += 1

        start = pairs[0][0]
        for node in outDegree:
            if outDegree[node] - inDegree[node] == 1:
                start = node
                break
        
        path = []

        def dfs(node):
            while adj[node]:
                dest = adj[node].pop()
                dfs(dest)
            path.append(node)

        dfs(start)
        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]


