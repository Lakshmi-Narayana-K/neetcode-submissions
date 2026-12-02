
class Solution:
    def countSubIslands(self, grid1: List[List[int]], grid2: List[List[int]]) -> int:
        m, n = len(grid1), len(grid1[0])

        seen = set()
        cnt = 0

        dirs = [[-1, 0], [1, 0], [0, -1], [0, 1]]

        def bfs(i, j):
            queue = deque()
            queue.append((i, j))
            seen.add((i, j))

            isSubIsland = True

            while queue:
                r, c = queue.popleft()

                if grid1[r][c] == 0:
                    isSubIsland = False

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc

                    if (0 <= nr < m and
                        0 <= nc < n and
                        grid2[nr][nc] == 1 and
                        (nr, nc) not in seen):

                        queue.append((nr, nc))
                        seen.add((nr, nc))

            return isSubIsland

        for i in range(m):
            for j in range(n):
                if grid2[i][j] == 1 and (i, j) not in seen:
                    if bfs(i, j):
                        cnt += 1

        return cnt
