from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class ProductOfNumbers:

    def __init__(self):
        self.stream = []
        self.prod = [1]

    def add(self, num: int) -> None:
        self.stream.append(num)
        if(num==0):
            self.prod = [1]
        else:
            self.prod.append(self.prod[-1]*num)
            
    def getProduct(self, k: int) -> int:
        n = len(self.prod)-1
        if(k>n):
            return 0
        return self.prod[n]//self.prod[n-k]

# time complexity: O(1)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))