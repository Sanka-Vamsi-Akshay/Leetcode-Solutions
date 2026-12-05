class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        res = 0
        def landArea(r: int, c: int) -> int:
            grid[r][c] = 0
            d1 = landArea(r - 1, c) if r > 0 and grid[r - 1][c] == 1 else 0
            d2 = landArea(r + 1, c) if r < m - 1 and grid[r + 1][c] == 1 else 0
            d3 = landArea(r, c - 1) if c > 0 and grid[r][c - 1] == 1 else 0
            d4 = landArea(r, c + 1) if c < n - 1 and grid[r][c + 1] == 1 else 0
            return 1 + d1 + d2 + d3 + d4
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0: continue
                res = max(res, landArea(r, c))
        return res