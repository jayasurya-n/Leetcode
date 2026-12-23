from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        ans = 0
        last = [-1]*26
        for i,ch in enumerate(s):
            ind = ord(ch)-ord('a')
            ans+=(i-last[ind])*(n-i)
            last[ind] = i
        return ans

# time complexity: O(n)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))