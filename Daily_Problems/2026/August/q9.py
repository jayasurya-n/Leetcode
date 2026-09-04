from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n = len(piles)
        # dp[i][m]: max piles A can get
        dp = [[0]*(n+1) for _ in range(n+1)]

        suffixSum = [0]*(n+1)
        for i in range(n-1,-1,-1):
            suffixSum[i] = suffixSum[i+1]+piles[i]

        for i in range(n-1,-1,-1):
            for m in range(1,n+1):
                if(i+2*m>=n):
                    dp[i][m] = suffixSum[i] 
                else:
                    for x in range(1,2*m+1):
                        dp[i][m] = max(dp[i][m],suffixSum[i]-dp[i+x][max(x,m)])
        return dp[0][1]

# time complexity: O(n^3)
# space complexity: O(n^2)
if __name__ == "__main__":
    for _ in range(ii()):
        arr = lii()
        print(Solution().stoneGameII(arr))