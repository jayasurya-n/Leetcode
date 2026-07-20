from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        return n
        # oddSum = n*n
        # evenSum = oddSum+n
        # return math.gcd(oddSum, evenSum)

# time complexity: O(1),O(logn)
# space complexity: O(1),O(logn)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))