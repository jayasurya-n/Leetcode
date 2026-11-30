from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n  = len(nums)
        suffix = [-1]*n

        for i in range(n-1,-1,-1):
            suffix[i] = min((suffix[i+1] if i<n-1 else 10**9),nums[i])

        curr = 0
        for i in range(n):
            curr = max(curr,nums[i])
            if(curr-suffix[i]<=k):
                return i
        return -1

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))