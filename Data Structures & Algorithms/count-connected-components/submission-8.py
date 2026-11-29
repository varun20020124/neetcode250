class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        def bfs(start):
            visited.add(start)
            q = deque()
            q.append(start)
            while q:
                node = q.popleft()
                for adj in graph[node]:
                    if adj not in visited:
                        visited.add(adj)
                        q.append(adj)

        graph = defaultdict(list)
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        count = 0
        visited = set()
        for i in range(n):
            if i not in visited:
                bfs(i)
                count+=1
        return count