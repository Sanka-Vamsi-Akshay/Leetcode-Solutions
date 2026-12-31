from heapq import heapify, heappush, heappop
class MedianFinder:

    def __init__(self):
        self.tmp = 0
        self.s1 = []
        self.s2 = []
        heapify(self.s1)
        heapify(self.s2)

    def addNum(self, num: int) -> None:
        if self.tmp == 0:
            heappush(self.s2, num)
            heappush(self.s1, -heappop(self.s2))
        else:
            heappush(self.s1, -num)
            heappush(self.s2, -heappop(self.s1))
        self.tmp ^= 1

    def findMedian(self) -> float:
        if self.tmp == 0: return (-self.s1[0] + self.s2[0]) / 2
        return -self.s1[0]

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()