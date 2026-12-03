class Solution:
    def countBattleships(self, board: list[list[str]]) -> int:
        cnt = 0
        m = len(board)
        n = len(board[0])
        def removeBattleship(r: int, c: int) -> None:
            while r < m - 1 and board[r + 1][c] == "X":
                board[r + 1][c] = "."
                r += 1
            while c < n - 1 and board[r][c + 1] == "X":
                board[r][c + 1] = "."
                c += 1
        for r in range(m):
            for c in range(n):
                if board[r][c] == ".":
                    continue
                cnt += 1
                board[r][c] = "."
                removeBattleship(r, c)
        return cnt