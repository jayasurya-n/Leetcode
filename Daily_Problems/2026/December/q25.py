from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if (presses==0):
            return 1
        if(n==1):
            return 2
        if(n==2):
            return 3 if presses==1 else 4

        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8


# time complexity: O(1)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))