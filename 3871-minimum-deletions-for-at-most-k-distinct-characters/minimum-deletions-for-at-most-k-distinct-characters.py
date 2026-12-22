class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26
        for c in s: freq[ord(c) - 97] += 1
        freq.sort()
        return sum(freq[:-k])