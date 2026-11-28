from collections import deque
from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        Run BFS whenever we encounter an unvisited "1".
        Each BFS explores one complete island.
        Increment the count for every new island.
        """
        m, n = len(grid), len(grid[0])
        visited = set()

        def bfs(i, j):
            visited.add((i, j))
            q = deque([(i, j)])

            while q:
                x, y = q.popleft()

                for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    nx, ny = x + dx, y + dy

                    if (0 <= nx < m and 0 <= ny < n
                        and grid[nx][ny] == "1"
                        and (nx, ny) not in visited):

                        visited.add((nx, ny))
                        q.append((nx, ny))

        count = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1" and (i, j) not in visited:
                    bfs(i, j)
                    count += 1

        return count

# Time Complexity: O(m * n)
# Space Complexity: O(m * n)