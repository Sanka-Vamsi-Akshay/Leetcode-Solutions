class Solution:
    def sumOfMultiples(self, n: int) -> int:
        tot = 0
        for i in range(3, n + 1, 3):
            tot += i
        for i in range(5, n + 1, 5):
            tot += i
        for i in range(7, n + 1, 7):
            tot += i
        for i in range(15, n + 1, 15):
            tot -= i
        for i in range(21, n + 1, 21):
            tot -= i
        for i in range(35, n + 1, 35):
            tot -= i
        for i in range(105, n + 1, 105):
            tot += i
        return tot