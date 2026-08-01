from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        n = len(nums)
        
        # dp[i][j]: max acheivable score difference for a player
        dp = [[0]*n for _ in range(n)]
        for i in range(n):
            dp[i][i] = nums[i]

        for l in range(2,n+1):
            for i in range(n-l+1):
                j = i+l-1
                dp[i][j] = max(nums[i]-dp[i+1][j],nums[j]-dp[i][j-1])
        return dp[0][n-1]>=0

        # n = len(nums)
        # # max acheivable score of player 1 and player2 when player1 starts
        # # dp[0][i][j] = [score1,score2]
        # # max acheivable score of player 1 and player2 when player2 starts
        # # dp[1][i][j] = [score1,score2]
        # dp = [[[[0]*2 for _ in range(2)] for _ in range(n)] for _ in range(n)]

        # for i in range(n):
        #     dp[i][i][0] = [nums[i],0] 
        #     dp[i][i][1] = [0,nums[i]] 

        # for l in range(2,n+1):
        #     for i in range(n-l+1):
        #         j = i+l-1
        #         score11,score21 = dp[i+1][j][1]     
        #         score12,score22 = dp[i][j-1][1]

        #         if(score11+nums[i]>score12+nums[j]):
        #             dp[i][j][0] = [score11+nums[i],score21]
        #         else:
        #             dp[i][j][0] = [score12+nums[j],score22]

        #         score11,score21 = dp[i+1][j][0]     
        #         score12,score22 = dp[i][j-1][0]
        #         if(score21+nums[i]>score22+nums[j]):
        #             dp[i][j][1] = [score11,score21+nums[i]]
        #         else:
        #             dp[i][j][1] = [score12,score22+nums[j]]              

        # return dp[0][n-1][0][0]>=dp[0][n-1][0][1]

        # n = len(nums)
        # def maxScores(i,j,turn):
        #     if(i>j):
        #         return [0,0]
            
        #     score1a,score2a = maxScores(i+1,j,1-turn) 
        #     score1b,score2b = maxScores(i,j-1,1-turn)
        #     if(turn==0):
        #         if(nums[i]+score1a>nums[j]+score1b):
        #             return [nums[i]+score1a,score2a]
        #         return [nums[j]+score1b,score2b]
        #     else:
        #         if(nums[i]+score2a>nums[j]+score2b):
        #                 return [score1a,nums[i]+score2a]
        #         return [score1b,nums[j]+score2b]

        # score1,score2 = maxScores(0,n-1,0)
        # return score1>=score2

# time complexity: O(n^2),O(n^2),O(2**n)
# space complexity: O(n^2),O(n^2),O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))