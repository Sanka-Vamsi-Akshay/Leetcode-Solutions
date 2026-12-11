class Solution:
    def arrangeCoins(self, n: int) -> int:
        l = 1
        r = n
        while l <= r:
            m = l + ((r - l) // 2)
            tmp = (m * (m + 1)) // 2
            if tmp < n:
                l = m + 1
            elif tmp > n:
                r = m - 1
            else:
                return m
        return r