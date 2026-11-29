class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # There should be 1 connected component
        # The number of nodes should be number of edges + 1
        if len(edges)+1!=n:
            return False
        def bfs(start):
            visited.add(start)
            q = deque()
            q.append(start)
            while q:
                node = q.popleft()
                for adj in graph[node]:
                    if adj not in visited:
                        q.append(adj)
                        visited.add(adj)
        graph = defaultdict(list)
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        visited = set()
        count = 0
        for i in range(n):
            if i not in visited:
                bfs(i)
                count += 1
        return count == 1