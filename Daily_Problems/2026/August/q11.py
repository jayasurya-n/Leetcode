from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        n = len(nums)

        tsum = nums[0]
        for i in range(1,n):
            if(nums[i]==nums[i-1]+1):
                tsum+=nums[i]
            else:
                break

        hash = set(nums)
        while tsum in hash:
            tsum+=1
        return tsum

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))