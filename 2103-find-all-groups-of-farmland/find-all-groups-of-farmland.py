class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        res = []
        m = len(land)
        n = len(land[0])
        for r in range(m):
            for c in range(n):
                if land[r][c] == 0: continue
                r2 = r
                c2 = c
                while r2 < m and land[r2][c2] == 1:
                    r2 += 1
                while c2 < n and land[r2 - 1][c2] == 1:
                    c2 += 1
                res.append([r, c, r2 - 1, c2 - 1])
                for r1 in range(r, r2):
                    for c1 in range(c, c2):
                        land[r1][c1] = 0
        return res