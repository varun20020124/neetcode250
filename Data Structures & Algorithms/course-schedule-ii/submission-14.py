from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        for u,v in prerequisites:
            graph[v].append(u)
        indegree = [0] * numCourses
        for i in range(numCourses):
            for adj in graph[i]:
                indegree[adj]+=1
        q = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        result = []
        while q:
            node = q.popleft()
            result.append(node)
            for adj in graph[node]:
                indegree[adj]-=1
                if indegree[adj] == 0:
                    q.append(adj)
        if len(result)==numCourses:
            return result
        else:
            return []