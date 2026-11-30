from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        ans = 0
        if(cost1+cost2<=costBoth):
            return cost1*need1+cost2*need2

        if(need1>need2):
            ans+=need2*costBoth
            ans+=(need1-need2)*min(costBoth,cost1)
        else:
            ans+=need1*costBoth
            ans+=(need2-need1)*min(costBoth,cost2)
        return ans

# time complexity: O(1)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))