from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        n = len(piles)
        
        # dp[i][j]: max acheivable score difference for a player
        dp = [[0]*n for _ in range(n)]
        for i in range(n):
            dp[i][i] = piles[i]

        for l in range(2,n+1):
            for i in range(n-l+1):
                j = i+l-1
                dp[i][j] = max(piles[i]-dp[i+1][j],piles[j]-dp[i][j-1])
        return dp[0][n-1]>=0

# time complexity: O(n^2)
# space complexity: O(n^2)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))