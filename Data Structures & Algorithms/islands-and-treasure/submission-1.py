class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        m , n = len(grid), len(grid[0])

        queue = deque()
        for i in range(m):
            for j in range(n):
                val = grid[i][j]

                if val == 0:
                    queue.append([i, j])
        

        while queue:
            r, c = queue.popleft()

            dirs = [[-1, 0], [1, 0], [0, 1], [0, -1]]

            for dr, dc in dirs:
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == INF:
                    grid[nr][nc] = grid[r][c] + 1
                    queue.append([nr, nc])