from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def maxProduct(self, n: int) -> int:
        fm = sm = -1
        while n:
            dig = n%10
            if(fm==-1):
                fm = dig
            else:
                if(fm>dig):
                    sm = max(sm,dig)
                else:
                    sm = fm
                    fm = dig
            n//=10

        return fm*sm

# time complexity: O(logn)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))