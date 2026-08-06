from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        n = len(stoneValue)
        dp = [0]*(n+1)

        for i in range(n-1,-1,-1):
            dp[i] = stoneValue[i]-dp[i+1]
            if(i+1<n):
                dp[i] = max(dp[i],stoneValue[i]+stoneValue[i+1]-dp[i+2])
            if(i+2<n):
                dp[i] = max(dp[i],stoneValue[i]+stoneValue[i+1]+stoneValue[i+2]-dp[i+3])

        if(dp[0]>0):
            return "Alice"
        elif(dp[0]==0):
            return "Tie"
        return "Bob"

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))