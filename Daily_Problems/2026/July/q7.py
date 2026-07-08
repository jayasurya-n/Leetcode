from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def sumAndMultiply(self, n: int) -> int:
        if(n==0):return 0

        x = tsum = 0
        pow = 1
        while n:
            dig = n%10
            if(dig):
                x+=pow*dig
                tsum+=dig
                pow*=10
            n//=10
        return x*tsum
    
        # x = tsum = 0
        # for ch in str(n):
        #     dig = int(ch)
        #     if(dig!=0):
        #         x = 10*x+dig
        #         tsum+=dig
        # return x*tsum

# time complexity: O(logn),O(logn)
# space complexity: O(logn),O(logn)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))