from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n  = len(nums)
        dp = [float('inf')]*(n+1)
        # dp[i+1]: min cost of array from i to n-1
        dp[n] = 0

        costPrefixSum = [0]*(n+1)
        prefixSum = [0]*(n+1)

        for i in range(n):
            costPrefixSum[i+1] = costPrefixSum[i]+cost[i]
            prefixSum[i+1] = prefixSum[i]+nums[i]

        for i in range(n-1,-1,-1):
            # i to j and j+1 to n-1 
            for j in range(i,n):
                newval = dp[j+1]
                newval += k*(costPrefixSum[n]-costPrefixSum[j+1])
                newval += (prefixSum[j+1]+k)*(costPrefixSum[j+1]-costPrefixSum[i])

                if newval<dp[i]:
                    dp[i] = newval

        return dp[0]
        
# time complexity: O(n^2)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))