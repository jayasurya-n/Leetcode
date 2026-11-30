from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def canAliceWin(self, n: int) -> bool:
        currentstoneRemoval = 10
        turn = 1
        while n>=currentstoneRemoval and currentstoneRemoval!=0:
            n-=currentstoneRemoval
            currentstoneRemoval-=1
            turn = 1-turn
        return turn!=1

# time complexity: O(n)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))