class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.freq = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.count = 1
        self.price_of = {}
        for i in range(len(products)):
            self.price_of[products[i]] = prices[i]

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        bills = 0
        for i in range(len(product)):
            bills = bills + self.price_of[product[i]] * amount[i]
        if (self.count % self.freq == 0):
            bills = ((100.0 -self.discount) / 100) * bills
        self.count = self.count + 1
        return bills


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)