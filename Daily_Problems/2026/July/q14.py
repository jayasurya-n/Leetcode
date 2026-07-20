from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def subsequencePairCount(self, nums: List[int]) -> int:
        n = len(nums)
        mod = 10**9+7
        m = max(nums)

        dp = [[0]*(m+1) for _ in range(m+1)]
        dp[0][0] = 1

        for i in range(n):
            newdp = [[0]*(m+1) for _ in range(m+1)]
            for g1 in range(m+1):
                for g2 in range(m+1):
                    newdp[g1][g2]+=dp[g1][g2]

                    newdp[math.gcd(g1,nums[i])][g2]+=dp[g1][g2]
                    newdp[math.gcd(g1,nums[i])][g2]%=mod
                    
                    newdp[g1][math.gcd(g2,nums[i])]+=dp[g1][g2]
                    newdp[g1][math.gcd(g2,nums[i])]%=mod
            
            dp = newdp
        
        ans = 0
        for g in range(1,m+1):
            ans+=dp[g][g]
            ans%=mod
        
        return ans

# time complexity: O(n*m*m)
# space complexity: O(m*m)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))