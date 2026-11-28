class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        """

        """
        def bfs(i,j):
            grid[i][j] = 0
            q = deque()
            q.append((i,j))
            count = 1
            directions = [(0,1),(1,0),(-1,0),(0,-1)]
            while q:
                x,y = q.popleft()
                for dx,dy in directions:
                    nx,ny = x+dx,y+dy
                    if 0<=nx<m and 0<=ny<n and grid[nx][ny] == 1:
                        count+=1
                        grid[nx][ny] = 0
                        q.append((nx,ny))
            return count

        max_area = 0
        m,n = len(grid), len(grid[0])
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    max_area = max(max_area, bfs(i,j))
        return max_area