class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        n = len(arr)
        i = 0
        vis = set()
        for idx, j in enumerate(arr):
            freq[j] = freq.get(j, 0) + 1
            if j not in vis:
                vis.add(j)
                arr[i], arr[idx] = arr[idx], arr[i]
                i += 1
        for j in range(i + 1):
            if freq[arr[j]] == 1:
                if k == 1: return arr[j]
                k -= 1
        return ""