class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        vis = set()
        m = len(board)
        n = len(board[0])
        def findLand(r, c):
            vis.add((r, c))
            if r != 0 and board[r - 1][c] == "O" and (r - 1, c) not in vis: findLand(r - 1, c)
            if r != m - 1 and board[r + 1][c] == "O" and (r + 1, c) not in vis: findLand(r + 1, c)
            if c != 0 and board[r][c - 1] == "O" and (r, c - 1) not in vis: findLand(r, c - 1)
            if c != n - 1 and board[r][c + 1] == "O" and (r, c + 1) not in vis: findLand(r, c + 1)
        for i in range(m):
            if board[i][0] == "X" or (i, 0) in vis:
                continue
            findLand(i, 0)
        for i in range(m):
            if board[i][n - 1] == "X" or (i, n - 1) in vis:
                continue
            findLand(i, n - 1)
        for i in range(1, n - 1):
            if board[0][i] == "X" or (0, i) in vis:
                continue
            findLand(0, i)
        for i in range(1, n - 1):
            if board[m - 1][i] == "X" or (m - 1, i) in vis:
                continue
            findLand(m - 1, i)
        for r in range(m):
            for c in range(n):
                if (r, c) not in vis:
                    board[r][c] = "X"