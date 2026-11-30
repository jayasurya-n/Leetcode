from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer = 0
        self.prices = dict()

        for id,price in zip(products,prices):
            self.prices[id] = price

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer+=1
        cost = 0
        for id,cnt in zip(product,amount):
            cost+=self.prices[id]*cnt

        if(self.customer==self.n):
            cost*=(100-self.discount)/100
            self.customer = 0

        return cost

        
# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)


# time complexity: O()
# space complexity: O()
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))