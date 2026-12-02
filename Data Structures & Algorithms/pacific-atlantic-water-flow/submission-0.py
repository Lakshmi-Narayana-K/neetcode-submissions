class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        rows, cols = len(heights), len(heights[0])

        finale = []
        dirs = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        def dfs(i, j, is_p, is_at, visited):
            stack = []
            stack.append((i, j))

            while stack:
                r, c = stack.pop()

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc

                    if (0 <= nr < rows and
                        0 <= nc < cols and
                        heights[nr][nc] <= heights[r][c] and (nr, nc) not in visited):
                        stack.append((nr, nc))
                        visited.add((nr, nc))

                    if nr < 0 or nc < 0:
                        is_p = True

                    if nr >= rows or nc >= cols:
                        is_at = True

            if is_p and is_at:
                finale.append([i, j])

        for i in range(rows):
            for j in range(cols):
                dfs(i, j, False, False, set())

        return finale