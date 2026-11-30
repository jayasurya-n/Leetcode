from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = inc = dec = 1
        for i in range(1,n):
            if(nums[i]>nums[i-1]):
                inc+=1
                dec=1
            elif(nums[i]<nums[i-1]):
                inc=1
                dec+=1
            else:
                inc = dec = 1
            ans = max(ans,inc,dec)
        return ans

# time complexity: O(n)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))