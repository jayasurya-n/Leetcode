from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def pathsWithMaxScore(self, board: List[str]) -> List[int]:
        n = len(board)
        mod = 10**9+7
        mini = -10**5

        # dp[i][j]: max score to reach (i,j) from (n-1,n-1)
        dp = [[mini]*(n+1) for _ in range(n+1)]
        cnt = [[0]*(n+1) for _ in range(n+1)]
        cnt[n-1][n-1] = 1
        dp[n-1][n-1] = 0

        for i in range(n-1,-1,-1):
            for j in range(n-1,-1,-1):
                if((i==n-1 and j==n-1) or board[i][j]=='X'):continue

                if(board[i][j]=='S' or board[i][j]=='E'):
                    val = 0
                else:
                    val = int(board[i][j])
            
                dp[i][j] = dp[i+1][j+1]+val
                cnt[i][j] = cnt[i+1][j+1]

                if(dp[i+1][j]+val>dp[i][j]):
                    dp[i][j] = dp[i+1][j]+val
                    cnt[i][j] = cnt[i+1][j]
                elif(dp[i+1][j]+val==dp[i][j]):
                    cnt[i][j]+=cnt[i+1][j]
                    cnt[i][j]%=mod

                if(dp[i][j+1]+val>dp[i][j]):
                    dp[i][j] = dp[i][j+1]+val
                    cnt[i][j] = cnt[i][j+1]
                elif(dp[i][j+1]+val==dp[i][j]):
                    cnt[i][j]+=cnt[i][j+1]
                    cnt[i][j]%=mod
        
        if(cnt[0][0]==0):
            return [0,0]
        
        return [dp[0][0],cnt[0][0]]

# time complexity: O(n^2)
# space complexity: O(n^2)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))