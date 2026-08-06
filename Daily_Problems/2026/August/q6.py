from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        while n:
            temp = n
            prod = 1
            while temp:
                prod*=temp%10
                temp//=10
            if(prod%t==0):
                return n
            n+=1

# time complexity: O(n)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))