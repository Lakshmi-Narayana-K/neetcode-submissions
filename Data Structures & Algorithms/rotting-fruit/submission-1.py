
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        queue = deque()
        fresh = 0

        for i in range(m):
            for j in range(n):
                val = grid[i][j]

                if val == 2:
                    queue.append([i, j])
                elif val == 1:
                    fresh += 1

        cnt = 0
        dirs = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        while queue and fresh > 0:
            size = len(queue)

            for _ in range(size):
                r, c = queue.popleft()

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc

                    if (0 <= nr < m and
                        0 <= nc < n and
                        grid[nr][nc] == 1):

                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append([nr, nc])

            cnt += 1

        if fresh > 0:
            return -1

        return cnt
