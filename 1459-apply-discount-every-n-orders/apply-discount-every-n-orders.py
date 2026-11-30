class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.prices = {i : j for i, j in zip(products, prices)}
        self.discount = (100 - discount) / 100
        self.n = n
        self.pos = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        tot = 0
        for i, j in zip(product, amount):
            tot += (self.prices[i] * j)
        self.pos = (self.pos + 1) % self.n
        if self.pos == 0:
            tot *= self.discount
        return tot


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)