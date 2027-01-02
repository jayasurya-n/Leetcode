from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for ch in s:
            if(ch.isdigit()):
                x = int(ch)
                if x>first:
                    second = first
                    first = x
                elif x<first and x>second:
                    second = x
        return second

# time complexity: O(n)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))