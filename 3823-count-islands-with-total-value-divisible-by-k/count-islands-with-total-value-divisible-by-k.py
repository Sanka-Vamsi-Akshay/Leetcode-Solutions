class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        m = len(grid)
        n = len(grid[0])
        cnt = 0
        def islandArea(r: int, c: int) -> int:
            val = grid[r][c]
            grid[r][c] = 0
            d1 = islandArea(r - 1, c) if r > 0 and grid[r - 1][c] != 0 else 0
            d2 = islandArea(r + 1, c) if r < m - 1 and grid[r + 1][c] != 0 else 0
            d3 = islandArea(r, c - 1) if c > 0 and grid[r][c - 1] != 0 else 0
            d4 = islandArea(r, c + 1) if c < n - 1 and grid[r][c + 1] != 0 else 0
            return val + d1 + d2 + d3 + d4
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    continue
                if islandArea(r, c) % k == 0: cnt += 1
        return cnt