class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.cnt = 0
        self.n = n
        self.products = products
        self.prices = prices
        self.discount = discount
        self.pricemap = dict(zip(products,prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.cnt+=1
        res = 0
        for i in range(len(product)):
            idx = product[i]
            quantity = amount[i]
            res+= self.pricemap[idx] * quantity
        
        if self.cnt == self.n:
            self.cnt = 0
            res = res - ((res * self.discount) / 100)
        
        return res

        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)