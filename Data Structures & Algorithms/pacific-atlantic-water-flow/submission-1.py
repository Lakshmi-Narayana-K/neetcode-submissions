
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        rows, cols = len(heights), len(heights[0])

        pacific = set()
        atlantic = set()

        dirs = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        def dfs(r, c, visited):
            stack = [(r, c)]
            visited.add((r, c))

            while stack:
                r, c = stack.pop()

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc

                    if (0 <= nr < rows and
                        0 <= nc < cols and
                        (nr, nc) not in visited and
                        heights[nr][nc] >= heights[r][c]):

                        stack.append((nr, nc))
                        visited.add((nr, nc))

        # Pacific: Top row and Left column
        for i in range(rows):
            dfs(i, 0, pacific)

        for j in range(cols):
            dfs(0, j, pacific)

        # Atlantic: Bottom row and Right column
        for i in range(rows):
            dfs(i, cols - 1, atlantic)

        for j in range(cols):
            dfs(rows - 1, j, atlantic)

        return [list(cell) for cell in pacific & atlantic]
