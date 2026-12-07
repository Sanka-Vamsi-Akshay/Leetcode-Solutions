class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        res = 0
        def catchFish(r: int, c: int) -> int:
            tmp = grid[r][c]
            grid[r][c] = 0
            d1 = catchFish(r - 1, c) if r > 0 and grid[r - 1][c] != 0 else 0
            d2 = catchFish(r + 1, c) if r < m - 1 and grid[r + 1][c] != 0 else 0
            d3 = catchFish(r, c - 1) if c > 0 and grid[r][c - 1] != 0 else 0
            d4 = catchFish(r, c + 1) if c < n - 1 and grid[r][c + 1] != 0 else 0
            return tmp + d1 + d2 + d3 + d4
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0: continue
                res = max(res, catchFish(r, c))
        return res