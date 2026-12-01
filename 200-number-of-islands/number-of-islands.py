class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        cnt = 0
        def deleteIsland(row, col):
            grid[row][col] = "0"
            if row != 0 and grid[row - 1][col] == "1":
                deleteIsland(row - 1, col)
            if row != m - 1 and grid[row + 1][col] == "1":
                deleteIsland(row + 1, col)
            if col != 0 and grid[row][col - 1] == "1":
                deleteIsland(row, col - 1)
            if col != n - 1 and grid[row][col + 1] == "1":
                deleteIsland(row, col + 1)
        for r in range(m):
            for c in range(n):
                if grid[r][c] == "1":
                    cnt += 1
                    deleteIsland(r, c)
        return cnt