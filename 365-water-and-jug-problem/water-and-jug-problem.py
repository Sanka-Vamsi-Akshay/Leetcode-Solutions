class Solution:
    def GCD(self, n1, n2):
        if n1 < n2:
            return self.GCD(n2, n1)
        return n2 if n1 % n2 == 0 else self.GCD(n2, n1 % n2)
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        if (x + y) < target: return False
        return target % self.GCD(x, y) == 0