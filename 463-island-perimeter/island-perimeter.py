class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        vis = set()
        def findPerimeter(r: int, c: int) -> int:
            grid[r][c] = 0
            vis.add((r, c))
            d1 = d2 = d3 = d4 = 0
            if r > 0:
                if grid[r - 1][c] == 0:
                    if (r - 1, c) not in vis: d1 = 1
                else: d1 = findPerimeter(r - 1, c)
            else: d1 = 1
            if r < m - 1:
                if grid[r + 1][c] == 0:
                    if (r + 1, c) not in vis: d2 = 1
                else: d2 = findPerimeter(r + 1, c)
            else: d2 = 1
            if c > 0:
                if grid[r][c - 1] == 0:
                    if (r, c - 1) not in vis: d3 = 1
                else: d3 = findPerimeter(r, c - 1)
            else: d3 = 1
            if c < n - 1:
                if grid[r][c + 1] == 0:
                    if (r, c + 1) not in vis: d4 = 1
                else: d4 = findPerimeter(r, c + 1)
            else: d4 = 1
            return d1 + d2 + d3 + d4
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1: return findPerimeter(r, c)