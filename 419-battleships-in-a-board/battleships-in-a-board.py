class Solution:
    def countBattleships(self, board: list[list[str]]) -> int:
        m = len(board)
        n = len(board[0])
        cnt = 0
        for r in range(m):
            for c in range(n):
                if board[r][c] == "." or (r > 0 and board[r - 1][c] == "X") or (c > 0 and board[r][c - 1] == "X"):
                    continue
                cnt += 1
        return cnt