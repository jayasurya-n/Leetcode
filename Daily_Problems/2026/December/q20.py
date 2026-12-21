from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        stack = []

        minVal = 0
        for j in range(n+1):
            while stack and (j==n or nums[stack[-1]]>=nums[j]):
                i = stack.pop()
                left = stack[-1] if stack else -1
                minVal+=nums[i]*(i-left)*(j-i)
            stack.append(j)

        stack = []
        maxVal = 0
        for j in range(n+1):
            while stack and (j==n or nums[stack[-1]]<=nums[j]):
                i = stack.pop()
                left = stack[-1] if stack else -1
                maxVal+=nums[i]*(i-left)*(j-i)
            stack.append(j)

        return maxVal-minVal 

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))