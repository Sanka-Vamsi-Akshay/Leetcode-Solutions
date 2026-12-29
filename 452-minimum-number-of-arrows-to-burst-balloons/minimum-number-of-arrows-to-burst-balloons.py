class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key = lambda x : x[1])
        prev = float("-inf")
        arrows = 0
        for start, end in points:
            if start <= prev and end >= prev: continue
            arrows += 1
            prev = end
        return arrows